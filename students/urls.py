from rest_framework.routers import DefaultRouter

from .views import (
    StudentViewSet,
    DepartmentViewSet,
    CourseViewSet
)


router = DefaultRouter()

router.register(
    "students",
    StudentViewSet
)

router.register(
    "departments",
    DepartmentViewSet
)

router.register(
    "courses",
    CourseViewSet
)


urlpatterns = router.urls
