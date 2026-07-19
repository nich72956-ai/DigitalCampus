from django.db.models.signals import post_save
from django.dispatch import receiver

from django.contrib.auth.models import User, Group


from .models import UserProfile



@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):

    if created:

        UserProfile.objects.create(
            user=instance
        )


        student_group, created = Group.objects.get_or_create(
            name="Student"
        )

        security_group, created = Group.objects.get_or_create(
            name="Security Officer"
        )

        reception_group, created = Group.objects.get_or_create(
            name="Receptionist"
        )

        admin_group, created = Group.objects.get_or_create(
            name="Administrator"
        )
