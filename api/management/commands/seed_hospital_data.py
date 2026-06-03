from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from api.models import Appointment, Department, Doctor, MedicalRecord, Patient


class Command(BaseCommand):
    help = "Create simple, repeatable dummy data for the hospital API."

    def handle(self, *args, **options):
        department, _ = Department.objects.get_or_create(
            name="Cardiology",
            defaults={"description": "Heart and cardiovascular care."},
        )
        doctor, _ = Doctor.objects.get_or_create(
            email="doctor.demo@hospital.test",
            defaults={
                "name": "Dr. Budi Santoso",
                "specialization": "Cardiologist",
                "phone": "081234567890",
                "department": department,
            },
        )
        patient, _ = Patient.objects.get_or_create(
            email="patient.demo@hospital.test",
            defaults={
                "name": "Siti Aminah",
                "gender": Patient.Gender.FEMALE,
                "birth_date": "1995-06-15",
                "address": "Jakarta",
                "phone": "081298765432",
            },
        )
        appointment, _ = Appointment.objects.get_or_create(
            patient=patient,
            doctor=doctor,
            defaults={
                "appointment_date": timezone.now() + timedelta(days=1),
                "complaint": "Recurring chest discomfort.",
                "status": Appointment.Status.CONFIRMED,
            },
        )
        MedicalRecord.objects.get_or_create(
            appointment=appointment,
            defaults={
                "diagnosis": "Initial cardiovascular evaluation required.",
                "treatment": "Schedule ECG and blood pressure monitoring.",
                "prescription": "",
                "notes": "Dummy data for demo purposes.",
            },
        )
        self.stdout.write(self.style.SUCCESS("Hospital dummy data is ready."))
