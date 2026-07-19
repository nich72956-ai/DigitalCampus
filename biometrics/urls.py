from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    FingerprintViewSet,
    fingerprint_register,
    fingerprint_authenticate
)


router = DefaultRouter()


router.register(
    "fingerprints",
    FingerprintViewSet
)


urlpatterns = [

    path(
        "",
        include(router.urls)
    ),

    path(
        "fingerprint-register/",
        fingerprint_register
    ),

    path(
        "fingerprint-auth/",
        fingerprint_authenticate
    ),

]
