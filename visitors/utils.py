import qrcode

from io import BytesIO

from django.core.files import File



def generate_visitor_qr(visitor):

    qr_data = (
        f"VISITOR-{visitor.id}-{visitor.national_id}"
    )


    qr = qrcode.make(qr_data)


    buffer = BytesIO()

    qr.save(
        buffer,
        format="PNG"
    )


    filename = (
        f"visitor_{visitor.id}.png"
    )


    visitor.qr_code.save(
        filename,
        File(buffer),
        save=False
    )


    visitor.save()
