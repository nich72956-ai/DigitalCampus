from django.db import models


class Visitor(models.Model):

    STATUS_CHOICES = (
        ("INSIDE", "Inside Campus"),
        ("LEFT", "Left Campus"),
    )


    full_name = models.CharField(
        max_length=150
    )


    phone = models.CharField(
        max_length=20
    )


    national_id = models.CharField(
        max_length=50,
        unique=True
    )


    person_visiting = models.CharField(
        max_length=150
    )


    reason = models.TextField()


    qr_code = models.ImageField(
        upload_to="visitor_qr/",
        blank=True,
        null=True
    )


    entry_time = models.DateTimeField(
        auto_now_add=True
    )


    exit_time = models.DateTimeField(
        blank=True,
        null=True
    )


    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="INSIDE"
    )


    def __str__(self):
        return self.full_name
