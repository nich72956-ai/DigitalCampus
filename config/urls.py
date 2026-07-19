from django.urls import path, include
from django.contrib import admin

from dashboard.views import dashboard_page


urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "api/",
        include("students.urls")
    ),

    path(
        "api/",
        include("access_control.urls")
    ),

    path(
        "api/",
        include("visitors.urls")
    ),

    path(
        "api/",
        include("biometrics.urls")
    ),

    path(
        "api/dashboard/",
        include("dashboard.urls")
    ),

    path(
        "dashboard/",
        dashboard_page,
        name="dashboard"
    ),

]
