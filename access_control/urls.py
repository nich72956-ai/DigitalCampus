from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    GateViewSet,
    AccessLogViewSet,
    check_in
)


router = DefaultRouter()


router.register(
    "gates",
    GateViewSet
)


router.register(
    "access-logs",
    AccessLogViewSet
)


urlpatterns = router.urls + [

    path(
        "check-in/",
        check_in
    ),

]
