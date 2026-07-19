from django.contrib import admin
from .models import Department, Course, Student


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "department")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "admission_number",
        "first_name",
        "last_name",
        "department",
        "course",
        "year_of_study",
    )

    search_fields = (
        "admission_number",
        "first_name",
        "last_name",
        "email",
    )
