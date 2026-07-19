from django.db import models

from students.models import Student



class Fingerprint(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="fingerprint"
    )


    fingerprint_template = models.TextField(
        help_text="Encrypted fingerprint template from scanner SDK"
    )


    device_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    is_active = models.BooleanField(
        default=True
    )


    def __str__(self):

        return f"{self.student} fingerprint"
