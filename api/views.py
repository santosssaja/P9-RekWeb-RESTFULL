from django.db.models.deletion import ProtectedError
from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .filters import AppointmentFilter
from .models import Appointment, Department, Doctor, MedicalRecord, Patient
from .serializers import (
    AppointmentSerializer,
    DepartmentSerializer,
    DoctorSerializer,
    MedicalRecordSerializer,
    PatientSerializer,
    RegisterSerializer,
    UserSerializer,
)


def api_response(data=None, *, message, status_code=status.HTTP_200_OK):
    response = Response(data, status=status_code)
    response.api_message = message
    return response


class BaseModelViewSet(viewsets.ModelViewSet):
    ordering = ["-created_at"]

    def finalize_response(self, request, response, *args, **kwargs):
        if response.status_code < 400 and not hasattr(response, "api_message"):
            response.api_message = {
                "list": "Data retrieved successfully",
                "retrieve": "Data retrieved successfully",
                "create": "Data created successfully",
                "update": "Data updated successfully",
                "partial_update": "Data updated successfully",
            }.get(self.action, "Request successful")
        return super().finalize_response(request, response, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        try:
            self.perform_destroy(instance)
        except ProtectedError:
            return api_response(
                {"detail": "This record is still referenced by other data."},
                message="Delete failed",
                status_code=status.HTTP_409_CONFLICT,
            )
        return api_response(data=None, message="Data deleted successfully")


class DepartmentViewSet(BaseModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    ordering_fields = ["created_at", "name"]


class DoctorViewSet(BaseModelViewSet):
    queryset = Doctor.objects.select_related("department")
    serializer_class = DoctorSerializer
    search_fields = ["name", "specialization", "email"]
    ordering_fields = ["created_at", "name", "specialization"]


class PatientViewSet(BaseModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    search_fields = ["name", "email", "phone"]
    ordering_fields = ["created_at", "name", "birth_date"]


class AppointmentViewSet(BaseModelViewSet):
    queryset = Appointment.objects.select_related("patient", "doctor")
    serializer_class = AppointmentSerializer
    filterset_class = AppointmentFilter
    ordering_fields = ["created_at", "appointment_date", "status"]


class MedicalRecordViewSet(BaseModelViewSet):
    queryset = MedicalRecord.objects.select_related(
        "appointment",
        "appointment__patient",
        "appointment__doctor",
    )
    serializer_class = MedicalRecordSerializer
    ordering_fields = ["created_at"]


class RegisterView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return api_response(
            UserSerializer(user).data,
            message="User registered successfully",
            status_code=status.HTTP_201_CREATED,
        )


class MeView(APIView):
    def get(self, request):
        return api_response(
            UserSerializer(request.user).data,
            message="Profile retrieved successfully",
        )


class LoginView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        response.api_message = "Login successful"
        return response


class RefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        response.api_message = "Token refreshed successfully"
        return response
