from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AppointmentViewSet,
    DepartmentViewSet,
    DoctorViewSet,
    LoginView,
    MedicalRecordViewSet,
    MeView,
    PatientViewSet,
    RefreshView,
    RegisterView,
)


router = DefaultRouter()
router.register("departments", DepartmentViewSet)
router.register("doctors", DoctorViewSet)
router.register("patients", PatientViewSet)
router.register("appointments", AppointmentViewSet)
router.register("medical-records", MedicalRecordViewSet)

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/refresh/", RefreshView.as_view(), name="refresh"),
    path("auth/me/", MeView.as_view(), name="me"),
    path("", include(router.urls)),
]
