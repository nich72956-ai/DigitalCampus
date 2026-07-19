from .views import dashboard_page
from django.urls import path

from .views import (
    dashboard_summary,
    campus_status,
    evacuation_list
)


urlpatterns = [

    path(
        "summary/",
        dashboard_summary
    ),

    path(
        "campus-status/",
        campus_status
    ),

    path(
        "evacuation-list/",
        evacuation_list
    ),
    path(
    "",
    dashboard_page,
    name="dashboard"
),


]
