from django_filters import rest_framework as filters

from .models import Appointment


class AppointmentFilter(filters.FilterSet):
    doctor_id = filters.NumberFilter(field_name="doctor_id")
    patient_id = filters.NumberFilter(field_name="patient_id")
    status = filters.ChoiceFilter(choices=Appointment.Status.choices)

    class Meta:
        model = Appointment
        fields = ["doctor_id", "patient_id", "status"]
