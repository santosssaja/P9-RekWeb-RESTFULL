from datetime import timedelta

from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Appointment, Department, Doctor, MedicalRecord, Patient


class AuthAPITests(APITestCase):
    def test_register_login_and_get_profile(self):
        register_response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password": "strong-password-123",
                "first_name": "New",
                "last_name": "User",
            },
            format="json",
        )
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(register_response.json()["success"])
        self.assertTrue(User.objects.filter(username="newuser").exists())

        login_response = self.client.post(
            reverse("login"),
            {"username": "newuser", "password": "strong-password-123"},
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        access_token = login_response.json()["data"]["access"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")
        me_response = self.client.get(reverse("me"))
        self.assertEqual(me_response.status_code, status.HTTP_200_OK)
        self.assertEqual(me_response.json()["data"]["username"], "newuser")

    def test_main_endpoint_requires_authentication(self):
        response = self.client.get(reverse("department-list"))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(response.json()["success"])
        self.assertEqual(response.json()["message"], "Authentication failed")


class AuthenticatedAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            email="tester@example.com",
            password="strong-password-123",
        )
        token = RefreshToken.for_user(self.user).access_token
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        self.department = Department.objects.create(
            name="Cardiology",
            description="Heart care",
        )

    @staticmethod
    def patient_payload(email="patient@example.com"):
        return {
            "name": "Siti Aminah",
            "gender": "female",
            "birth_date": "1995-06-15",
            "address": "Jakarta",
            "phone": "081234567890",
            "email": email,
        }

    def doctor_payload(self, email="doctor@example.com"):
        return {
            "name": "Dr. Budi Santoso",
            "specialization": "Cardiologist",
            "email": email,
            "phone": "081298765432",
            "department_id": self.department.id,
        }


class PatientAPITests(AuthenticatedAPITestCase):
    def test_patient_crud_and_search(self):
        create_response = self.client.post(
            reverse("patient-list"),
            self.patient_payload(),
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        patient_id = create_response.json()["data"]["id"]

        list_response = self.client.get(reverse("patient-list"), {"search": "Siti"})
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(list_response.json()["data"]["count"], 1)

        update_response = self.client.patch(
            reverse("patient-detail", args=[patient_id]),
            {"address": "Bandung"},
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.json()["data"]["address"], "Bandung")

        delete_response = self.client.delete(
            reverse("patient-detail", args=[patient_id])
        )
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)
        self.assertIsNone(delete_response.json()["data"])
        self.assertFalse(Patient.objects.filter(pk=patient_id).exists())


class DoctorAPITests(AuthenticatedAPITestCase):
    def test_doctor_crud_and_search(self):
        create_response = self.client.post(
            reverse("doctor-list"),
            self.doctor_payload(),
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        doctor_id = create_response.json()["data"]["id"]
        self.assertEqual(
            create_response.json()["data"]["department_name"],
            "Cardiology",
        )

        list_response = self.client.get(reverse("doctor-list"), {"search": "Cardio"})
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(list_response.json()["data"]["count"], 1)

        update_response = self.client.patch(
            reverse("doctor-detail", args=[doctor_id]),
            {"phone": "081200000000"},
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)

        delete_response = self.client.delete(
            reverse("doctor-detail", args=[doctor_id])
        )
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)
        self.assertFalse(Doctor.objects.filter(pk=doctor_id).exists())


class AppointmentAPITests(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()
        self.doctor = Doctor.objects.create(
            name="Dr. Budi Santoso",
            specialization="Cardiologist",
            email="doctor@example.com",
            phone="081298765432",
            department=self.department,
        )
        self.patient = Patient.objects.create(**self.patient_payload())

    def appointment_payload(self, status_value="pending"):
        return {
            "patient_id": self.patient.id,
            "doctor_id": self.doctor.id,
            "appointment_date": (timezone.now() + timedelta(days=1)).isoformat(),
            "complaint": "Chest discomfort",
            "status": status_value,
        }

    def test_appointment_crud_and_filters(self):
        create_response = self.client.post(
            reverse("appointment-list"),
            self.appointment_payload(),
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        appointment_id = create_response.json()["data"]["id"]

        list_response = self.client.get(
            reverse("appointment-list"),
            {"doctor_id": self.doctor.id, "status": "pending"},
        )
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(list_response.json()["data"]["count"], 1)

        update_response = self.client.patch(
            reverse("appointment-detail", args=[appointment_id]),
            {"status": "completed"},
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.json()["data"]["status"], "completed")

        delete_response = self.client.delete(
            reverse("appointment-detail", args=[appointment_id])
        )
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)
        self.assertFalse(Appointment.objects.filter(pk=appointment_id).exists())

    def test_appointment_rejects_invalid_status(self):
        response = self.client.post(
            reverse("appointment-list"),
            self.appointment_payload(status_value="unknown"),
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.json()["success"])
        self.assertIn("status", response.json()["errors"])

    def test_referenced_patient_cannot_be_deleted(self):
        Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=timezone.now() + timedelta(days=1),
            complaint="Chest discomfort",
        )
        response = self.client.delete(
            reverse("patient-detail", args=[self.patient.id])
        )
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertFalse(response.json()["success"])

    def test_medical_record_crud(self):
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=timezone.now() + timedelta(days=1),
            complaint="Chest discomfort",
        )
        create_response = self.client.post(
            reverse("medicalrecord-list"),
            {
                "appointment_id": appointment.id,
                "diagnosis": "Hypertension",
                "treatment": "Routine monitoring",
                "prescription": "Medication A",
                "notes": "Follow up in two weeks",
            },
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        medical_record_id = create_response.json()["data"]["id"]

        update_response = self.client.patch(
            reverse("medicalrecord-detail", args=[medical_record_id]),
            {"notes": "Follow up in one week"},
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            update_response.json()["data"]["notes"],
            "Follow up in one week",
        )

        delete_response = self.client.delete(
            reverse("medicalrecord-detail", args=[medical_record_id])
        )
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)
        self.assertFalse(MedicalRecord.objects.filter(pk=medical_record_id).exists())
