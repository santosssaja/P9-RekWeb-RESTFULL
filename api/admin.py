from django.contrib import admin

from .models import Appointment, Department, Doctor, MedicalRecord, Patient


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "created_at"]
    search_fields = ["name"]


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "specialization", "department", "email"]
    list_filter = ["department"]
    search_fields = ["name", "specialization", "email"]


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "gender", "birth_date", "email"]
    list_filter = ["gender"]
    search_fields = ["name", "email", "phone"]


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ["id", "patient", "doctor", "appointment_date", "status"]
    list_filter = ["status", "doctor"]
    search_fields = ["patient__name", "doctor__name", "complaint"]


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ["id", "appointment", "created_at"]
    search_fields = ["diagnosis", "treatment", "appointment__patient__name"]
