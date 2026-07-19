from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from students.models import Student

from .models import Gate, AccessLog

from .serializers import (
    GateSerializer,
    AccessLogSerializer
)



class GateViewSet(viewsets.ModelViewSet):

    queryset = Gate.objects.all()

    serializer_class = GateSerializer



class AccessLogViewSet(viewsets.ModelViewSet):

    permission_classes = [
        IsAuthenticated
    ]

    queryset = AccessLog.objects.all()

    serializer_class = AccessLogSerializer



@api_view(["POST"])
def check_in(request):

    admission_number = request.data.get(
        "admission_number"
    )

    gate_id = request.data.get(
        "gate"
    )

    method = request.data.get(
        "method",
        "QR"
    )


    try:
        student = Student.objects.get(
            admission_number=admission_number
        )

    except Student.DoesNotExist:

        return Response(
            {
                "error": "Student not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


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

        authentication_method=method

    )


    return Response(
        {
            "message": f"{access_type} recorded",
            "student": student.first_name,
            "time": log.timestamp
        }
    )
