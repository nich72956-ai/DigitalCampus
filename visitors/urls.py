from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    VisitorViewSet,
    visitor_check_in,
    visitor_check_out
)


router = DefaultRouter()


router.register(
    "visitors",
    VisitorViewSet
)


urlpatterns = [

    path(
        "",
        include(router.urls)
    ),

    path(
        "visitor-check-in/",
        visitor_check_in
    ),

    path(
        "visitor-check-out/",
        visitor_check_out
    ),

]
