# Hospital REST API

REST API sederhana untuk mengelola data rumah sakit. Project ini dibuat dengan
Django REST Framework, PostgreSQL, dan JWT authentication. Struktur project
disengaja tetap ringkas agar mudah dijelaskan dan didemokan.

## Fitur

- CRUD departments, doctors, patients, appointments, dan medical records
- Relasi department-doctor, doctor-appointment, patient-appointment, dan
  appointment-medical record
- Register, login, refresh token, dan profile pengguna dengan JWT
- Search doctors dan patients
- Filter appointments berdasarkan `doctor_id`, `patient_id`, dan `status`
- Pagination dan ordering
- Response JSON konsisten
- Admin panel Django
- Dummy data command, dokumentasi API, ERD, dan Postman Collection

## Tech Stack

- Python 3.12+
- Django 5.2
- Django REST Framework 3.16
- PostgreSQL
- `djangorestframework-simplejwt`
- `django-filter`
- `psycopg`

## Instalasi

Masuk ke folder project:

```powershell
cd hospital_api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Salin konfigurasi environment:

```powershell
Copy-Item .env.example .env
```

## Konfigurasi PostgreSQL

Buat database PostgreSQL:

```sql
CREATE DATABASE hospital_db;
```

Sesuaikan `.env`:

```env
DB_ENGINE=postgresql
POSTGRES_DB=hospital_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

Jalankan migration:

```powershell
python manage.py migrate
```

Buat admin user dan data dummy opsional:

```powershell
python manage.py createsuperuser
python manage.py seed_hospital_data
```

Jalankan server:

```powershell
python manage.py runserver
```

API tersedia pada `http://127.0.0.1:8000/api/v1/` dan admin panel pada
`http://127.0.0.1:8000/admin/`.

## Menggunakan JWT

Register pengguna melalui `POST /api/v1/auth/register/`, lalu login:

```http
POST /api/v1/auth/login/
Content-Type: application/json

{
  "username": "demo",
  "password": "strong-password-123"
}
```

Gunakan access token dari response login untuk endpoint protected:

```http
Authorization: Bearer <access_token>
```

Jika access token kedaluwarsa, kirim refresh token ke
`POST /api/v1/auth/refresh/`.

## Query Pendukung

```text
GET /api/v1/doctors/?search=cardio
GET /api/v1/patients/?search=siti
GET /api/v1/appointments/?doctor_id=1&patient_id=1&status=pending
GET /api/v1/patients/?ordering=name&page=1&page_size=10
```

Ordering default adalah `-created_at`. Nilai maksimum `page_size` adalah `100`.

## Testing

Dengan PostgreSQL yang sudah dikonfigurasi di `.env`:

```powershell
python manage.py test
```

Untuk verifikasi cepat tanpa PostgreSQL, project juga menyediakan opsi SQLite
eksplisit:

```powershell
$env:DB_ENGINE="sqlite"
python manage.py test
```

Opsi SQLite hanya ditujukan untuk testing lokal. Konfigurasi aplikasi utama
tetap menggunakan PostgreSQL.

## Postman Collection

Import file `docs/Hospital_API.postman_collection.json` ke Postman. Collection
menyediakan variable:

- `base_url`: default `http://127.0.0.1:8000/api/v1`
- `access_token`: isi dengan access token dari response Login
- `refresh_token`: isi dengan refresh token dari response Login

Untuk demo CRUD berurutan, jalankan request delete sebagai tahap cleanup terakhir:
medical record, appointment, patient, doctor, lalu department. Urutan ini sesuai
dengan proteksi foreign key database.

### Import dari Postman Extension VS Code

1. Buka sidebar Postman di VS Code dan pastikan sudah sign in.
2. Klik ikon `Import` di bagian atas sidebar, lalu pilih `File`.
3. Pilih `docs/Hospital_API.postman_collection.json`.

Alternatifnya, buka Command Palette dengan `Ctrl+Shift+P`, jalankan
`Postman: Import`, pilih `File`, lalu pilih collection tersebut. Membuka file
JSON langsung dari Explorer VS Code tidak akan mengimpor collection.

Jika extension tetap menolak collection utama, coba import
`docs/Postman_Import_Smoke_Test.postman_collection.json`. File minimal tersebut
berguna untuk membedakan masalah extension atau sesi login dari masalah isi
collection.

Jika file smoke-test juga gagal:

1. Pastikan extension Postman sudah sign in dan sebuah team/workspace sudah
   dipilih.
2. Buka VS Code Settings, cari `Http: Proxy Support`, lalu pilih `override`.
3. Pada sidebar Postman, buka menu `Views and More Actions`, lalu pilih
   `Open Extension Log` untuk melihat pesan error importer.

## Dokumentasi

- [Dokumentasi API](docs/API_DOCUMENTATION.md)
- [ERD Database](docs/ERD.md)
- [Postman Collection](docs/Hospital_API.postman_collection.json)

## Alasan Desain RESTful

Setiap resource menggunakan URL berbentuk kata benda dan HTTP method standar:
`GET` untuk membaca, `POST` untuk membuat, `PUT/PATCH` untuk memperbarui, dan
`DELETE` untuk menghapus. DRF `ViewSet` dan `Router` menjaga pola endpoint tetap
konsisten. Data yang masih direferensikan dilindungi dari penghapusan agar
relasi database tidak rusak.
