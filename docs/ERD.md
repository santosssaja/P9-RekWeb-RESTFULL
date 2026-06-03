# ERD Hospital API

```mermaid
erDiagram
    DEPARTMENTS ||--o{ DOCTORS : has
    DOCTORS ||--o{ APPOINTMENTS : handles
    PATIENTS ||--o{ APPOINTMENTS : books
    APPOINTMENTS ||--o| MEDICAL_RECORDS : has

    DEPARTMENTS {
        bigint id PK
        varchar name UK
        text description
        datetime created_at
        datetime updated_at
    }

    DOCTORS {
        bigint id PK
        varchar name
        varchar specialization
        varchar email UK
        varchar phone
        bigint department_id FK
        datetime created_at
        datetime updated_at
    }

    PATIENTS {
        bigint id PK
        varchar name
        varchar gender
        date birth_date
        text address
        varchar phone
        varchar email UK
        datetime created_at
        datetime updated_at
    }

    APPOINTMENTS {
        bigint id PK
        bigint patient_id FK
        bigint doctor_id FK
        datetime appointment_date
        text complaint
        varchar status
        datetime created_at
        datetime updated_at
    }

    MEDICAL_RECORDS {
        bigint id PK
        bigint appointment_id FK,UK
        text diagnosis
        text treatment
        text prescription
        text notes
        datetime created_at
        datetime updated_at
    }
```

## Relasi

- Satu department memiliki banyak doctor.
- Satu doctor dapat menangani banyak appointment.
- Satu patient dapat memiliki banyak appointment.
- Satu appointment dapat memiliki maksimal satu medical record.
- Department, doctor, dan patient yang masih direferensikan tidak dapat
  dihapus. Medical record ikut terhapus jika appointment dihapus.
