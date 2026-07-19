from django.contrib import admin
from .models import Gate, AccessLog


@admin.register(Gate)
class GateAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "location",
    )


@admin.register(AccessLog)
class AccessLogAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "gate",
        "access_type",
        "authentication_method",
        "timestamp",
    )
