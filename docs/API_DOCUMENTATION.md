# API Documentation

Base URL:

```text
http://127.0.0.1:8000/api/v1
```

Endpoint protected memerlukan header:

```http
Authorization: Bearer <access_token>
```

## Response Format

Response sukses:

```json
{
  "success": true,
  "message": "Data retrieved successfully",
  "data": {}
}
```

Response error:

```json
{
  "success": false,
  "message": "Validation error",
  "errors": {
    "email": ["A record with this email already exists."]
  }
}
```

Response list menggunakan pagination di dalam `data`:

```json
{
  "success": true,
  "message": "Data retrieved successfully",
  "data": {
    "count": 1,
    "next": null,
    "previous": null,
    "results": []
  }
}
```

## Daftar Endpoint

### Authentication

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| POST | `/auth/register/` | Register user baru | Tidak |
| POST | `/auth/login/` | Login dan mendapatkan token JWT | Tidak |
| POST | `/auth/refresh/` | Mendapatkan access token baru | Tidak |
| GET | `/auth/me/` | Melihat profile user login | Ya |

### Departments

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| GET | `/departments/` | List departments | Ya |
| POST | `/departments/` | Membuat department | Ya |
| GET | `/departments/{id}/` | Detail department | Ya |
| PUT | `/departments/{id}/` | Mengganti seluruh data department | Ya |
| PATCH | `/departments/{id}/` | Mengubah sebagian data department | Ya |
| DELETE | `/departments/{id}/` | Menghapus department | Ya |

### Doctors

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| GET | `/doctors/` | List doctors | Ya |
| POST | `/doctors/` | Membuat doctor | Ya |
| GET | `/doctors/{id}/` | Detail doctor | Ya |
| PUT | `/doctors/{id}/` | Mengganti seluruh data doctor | Ya |
| PATCH | `/doctors/{id}/` | Mengubah sebagian data doctor | Ya |
| DELETE | `/doctors/{id}/` | Menghapus doctor | Ya |

### Patients

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| GET | `/patients/` | List patients | Ya |
| POST | `/patients/` | Membuat patient | Ya |
| GET | `/patients/{id}/` | Detail patient | Ya |
| PUT | `/patients/{id}/` | Mengganti seluruh data patient | Ya |
| PATCH | `/patients/{id}/` | Mengubah sebagian data patient | Ya |
| DELETE | `/patients/{id}/` | Menghapus patient | Ya |

### Appointments

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| GET | `/appointments/` | List appointments | Ya |
| POST | `/appointments/` | Membuat appointment | Ya |
| GET | `/appointments/{id}/` | Detail appointment | Ya |
| PUT | `/appointments/{id}/` | Mengganti seluruh data appointment | Ya |
| PATCH | `/appointments/{id}/` | Mengubah sebagian data appointment | Ya |
| DELETE | `/appointments/{id}/` | Menghapus appointment | Ya |

### Medical Records

| Method | URL | Deskripsi | Auth |
| --- | --- | --- | --- |
| GET | `/medical-records/` | List medical records | Ya |
| POST | `/medical-records/` | Membuat medical record | Ya |
| GET | `/medical-records/{id}/` | Detail medical record | Ya |
| PUT | `/medical-records/{id}/` | Mengganti seluruh medical record | Ya |
| PATCH | `/medical-records/{id}/` | Mengubah sebagian medical record | Ya |
| DELETE | `/medical-records/{id}/` | Menghapus medical record | Ya |

## Contoh Request Body

### Register

```json
{
  "username": "demo",
  "email": "demo@example.com",
  "password": "strong-password-123",
  "first_name": "Demo",
  "last_name": "User"
}
```

### Login

```json
{
  "username": "demo",
  "password": "strong-password-123"
}
```

Contoh response:

```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "refresh": "<refresh_token>",
    "access": "<access_token>"
  }
}
```

### Refresh Token

```json
{
  "refresh": "<refresh_token>"
}
```

### Department

```json
{
  "name": "Cardiology",
  "description": "Heart and cardiovascular care."
}
```

### Doctor

```json
{
  "name": "Dr. Budi Santoso",
  "specialization": "Cardiologist",
  "email": "doctor.demo@hospital.test",
  "phone": "081234567890",
  "department_id": 1
}
```

### Patient

```json
{
  "name": "Siti Aminah",
  "gender": "female",
  "birth_date": "1995-06-15",
  "address": "Jakarta",
  "phone": "081298765432",
  "email": "patient.demo@hospital.test"
}
```

Nilai `gender`: `male` atau `female`.

### Appointment

```json
{
  "patient_id": 1,
  "doctor_id": 1,
  "appointment_date": "2026-06-01T09:00:00+07:00",
  "complaint": "Recurring chest discomfort.",
  "status": "confirmed"
}
```

Nilai `status`: `pending`, `confirmed`, `cancelled`, atau `completed`.

### Medical Record

```json
{
  "appointment_id": 1,
  "diagnosis": "Hypertension",
  "treatment": "Routine monitoring",
  "prescription": "Medication A",
  "notes": "Follow up in two weeks."
}
```

## Search, Filter, Pagination, dan Ordering

| Resource | Query Parameter | Contoh |
| --- | --- | --- |
| Doctors | `search` | `/doctors/?search=cardio` |
| Patients | `search` | `/patients/?search=siti` |
| Appointments | `doctor_id` | `/appointments/?doctor_id=1` |
| Appointments | `patient_id` | `/appointments/?patient_id=1` |
| Appointments | `status` | `/appointments/?status=pending` |
| Semua list | `page`, `page_size` | `/patients/?page=1&page_size=10` |
| Semua list | `ordering` | `/patients/?ordering=name` |

Gunakan prefix `-` untuk descending ordering, misalnya
`/appointments/?ordering=-appointment_date`.

## Contoh Error

Validasi:

```json
{
  "success": false,
  "message": "Validation error",
  "errors": {
    "status": ["\"unknown\" is not a valid choice."]
  }
}
```

Belum login:

```json
{
  "success": false,
  "message": "Authentication failed",
  "errors": {
    "detail": "Authentication credentials were not provided."
  }
}
```

Delete data yang masih direferensikan:

```json
{
  "success": false,
  "message": "Delete failed",
  "errors": {
    "detail": "This record is still referenced by other data."
  }
}
```
