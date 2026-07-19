from django.db import models
from students.models import Student


class Gate(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    location = models.CharField(
        max_length=200
    )

    def __str__(self):
        return self.name



class AccessLog(models.Model):

    ACCESS_TYPE = [
        ("ENTRY", "Entry"),
        ("EXIT", "Exit"),
    ]

    AUTH_METHODS = [
        ("QR", "QR Code"),
        ("FINGERPRINT", "Fingerprint"),
        ("FACE", "Face Recognition"),
        ("MANUAL", "Manual"),
    ]


    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    gate = models.ForeignKey(
        Gate,
        on_delete=models.CASCADE
    )

    access_type = models.CharField(
        max_length=10,
        choices=ACCESS_TYPE
    )

    authentication_method = models.CharField(
        max_length=20,
        choices=AUTH_METHODS
    )

    timestamp = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return (
            f"{self.student} - "
            f"{self.access_type}"
        )
