import qrcode
from django.core.files import File
from io import BytesIO


def generate_student_qr(student):

    qr_data = (
        f"Admission Number: {student.admission_number}\n"
        f"Name: {student.first_name} {student.last_name}"
    )

    qr = qrcode.make(qr_data)

    buffer = BytesIO()

    qr.save(buffer, format="PNG")

    filename = f"{student.admission_number}.png"

    student.qr_code.save(
        filename,
        File(buffer),
        save=False
    )
