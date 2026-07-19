from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsAdministrator
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from students.models import Student

from access_control.models import Gate, AccessLog

from .models import Fingerprint
from .serializers import FingerprintSerializer



class FingerprintViewSet(viewsets.ModelViewSet):

    queryset = Fingerprint.objects.all()

    serializer_class = FingerprintSerializer

    permission_classes = [
        IsAdministrator
    ]



@api_view(["POST"])
def fingerprint_register(request):

    student_id = request.data.get(
        "student"
    )

    template = request.data.get(
        "fingerprint_template"
    )

    device = request.data.get(
        "device_id"
    )


    try:

        student = Student.objects.get(
            id=student_id
        )

    except Student.DoesNotExist:

        return Response(
            {
                "error": "Student not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


    fingerprint, created = Fingerprint.objects.update_or_create(

        student=student,

        defaults={
            "fingerprint_template": template,
            "device_id": device,
            "is_active": True
        }

    )


    return Response(
        {
            "message": "Fingerprint registered",
            "student": student.first_name,
            "fingerprint_id": fingerprint.id
        }
    )



@api_view(["POST"])
def fingerprint_authenticate(request):

    template = request.data.get(
        "fingerprint_template"
    )

    gate_id = request.data.get(
        "gate"
    )


    try:

        fingerprint = Fingerprint.objects.get(
            fingerprint_template=template,
            is_active=True
        )

    except Fingerprint.DoesNotExist:

        return Response(
            {
                "error": "Fingerprint not recognised"
            },
            status=status.HTTP_404_NOT_FOUND
        )


    student = fingerprint.student


    try:

        gate = Gate.objects.get(
            id=gate_id
        )

    except Gate.DoesNotExist:

        return Response(
            {
                "error": "Gate not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


    last_record = AccessLog.objects.filter(
        student=student
    ).order_by(
        "-timestamp"
    ).first()


    if (
        last_record
        and last_record.access_type == "ENTRY"
    ):

        access_type = "EXIT"

    else:

        access_type = "ENTRY"


    log = AccessLog.objects.create(

        student=student,

        gate=gate,

        access_type=access_type,

        authentication_method="FINGERPRINT"

    )


    return Response(
        {
            "message": "Fingerprint accepted",
            "student": student.first_name,
            "action": access_type,
            "time": log.timestamp
        }
    )
