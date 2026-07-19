from django.shortcuts import render
from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response

from students.models import Student
from visitors.models import Visitor
from access_control.models import AccessLog


@api_view(["GET"])
def dashboard_summary(request):

    today = timezone.now().date()

    total_students = Student.objects.count()

    total_visitors = Visitor.objects.count()

    currently_inside = Visitor.objects.filter(
        status="INSIDE"
    ).count()

    today_entries = AccessLog.objects.filter(
        access_type="ENTRY",
        timestamp__date=today
    ).count()

    today_exits = AccessLog.objects.filter(
        access_type="EXIT",
        timestamp__date=today
    ).count()

    recent = AccessLog.objects.order_by(
        "-timestamp"
    )[:10]

    recent_activity = []

    for log in recent:

        recent_activity.append(
            {
                "student": str(log.student),

                "gate": str(log.gate),

                "action": log.access_type,

                "method": log.authentication_method,

                "time": log.timestamp
            }
        )

    return Response(
        {
            "total_students": total_students,

            "total_visitors": total_visitors,

            "currently_inside": currently_inside,

            "today_entries": today_entries,

            "today_exits": today_exits,

            "recent_activity": recent_activity
        }
    )


@api_view(["GET"])
def campus_status(request):

    students_inside = []

    all_students = Student.objects.all()

    for student in all_students:

        last_record = AccessLog.objects.filter(
            student=student
        ).order_by(
            "-timestamp"
        ).first()

        if last_record and last_record.access_type == "ENTRY":

            students_inside.append(
                {
                    "name": str(student),

                    "type": "Student",

                    "entry_time": last_record.timestamp,

                    "gate": str(last_record.gate),

                    "method": last_record.authentication_method
                }
            )


    visitors_inside = []

    visitors = Visitor.objects.filter(
        status="INSIDE"
    )

    for visitor in visitors:

        visitors_inside.append(
            {
                "name": visitor.full_name,

                "type": "Visitor",

                "visiting": visitor.person_visiting,

                "entry_time": visitor.entry_time
            }
        )


    return Response(
        {
            "students_inside": len(students_inside),

            "visitors_inside": len(visitors_inside),

            "total_inside":
                len(students_inside)
                +
                len(visitors_inside),

            "people_inside":
                students_inside
                +
                visitors_inside
        }
    )


@api_view(["GET"])
def evacuation_list(request):

    students = []

    all_students = Student.objects.all()

    for student in all_students:

        last_record = AccessLog.objects.filter(
            student=student
        ).order_by(
            "-timestamp"
        ).first()

        if last_record and last_record.access_type == "ENTRY":

            students.append(
                {
                    "name": str(student),

                    "admission_number":
                        student.admission_number,

                    "department":
                        str(student.department),

                    "course":
    str(student.course),


                    "entry_time":
                        last_record.timestamp,

                    "gate":
                        str(last_record.gate),

                    "method":
                        last_record.authentication_method
                }
            )


    visitors = []

    inside_visitors = Visitor.objects.filter(
        status="INSIDE"
    )

    for visitor in inside_visitors:

        visitors.append(
            {
                "name":
                    visitor.full_name,

                "visiting":
                    visitor.person_visiting,

                "reason":
                    visitor.reason,

                "entry_time":
                    visitor.entry_time
            }
        )


    return Response(
        {
            "generated_at":
                timezone.now(),

            "total_people_inside":
                len(students)
                +
                len(visitors),

            "students":
                students,

            "visitors":
                visitors
        }
    )
def dashboard_page(request):
    return render(
        request,
        "dashboard/dashboard.html"
    )
