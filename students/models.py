from django.db import models
from .utils import generate_student_qr



class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="courses"
    )

    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class Student(models.Model):

    YEAR_CHOICES = [
        ("1", "First Year"),
        ("2", "Second Year"),
        ("3", "Third Year"),
        ("4", "Fourth Year"),
        ("5", "Fifth Year"),
    ]

    admission_number = models.CharField(
        max_length=50,
        unique=True
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    email = models.EmailField(
        unique=True
    )

    phone = models.CharField(
        max_length=20
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True
    )

    year_of_study = models.CharField(
        max_length=1,
        choices=YEAR_CHOICES
    )

    photo = models.ImageField(
        upload_to="students/photos/",
        blank=True,
        null=True
    )
    qr_code = models.ImageField(
    upload_to="students/qrcodes/",
    blank=True,
    null=True
)


    fingerprint_template = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.admission_number} - {self.first_name} {self.last_name}"


    def save(self, *args, **kwargs):

        creating = self.pk is None

        super().save(*args, **kwargs)

        if creating and not self.qr_code:
            generate_student_qr(self)
            super().save(update_fields=["qr_code"])
