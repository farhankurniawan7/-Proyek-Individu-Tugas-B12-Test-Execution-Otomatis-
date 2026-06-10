# White Box Testing (WBT) Test Cases

**Target Application**: Student Task Manager (Backend - FastAPI)
**Testing Framework**: Pytest

| ID | Modul | Tujuan Pengujian | Input Data | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| WBT-DB-01 | Database | Menguji koneksi ke database | `None` | Koneksi berhasil, query sederhana mengembalikan hasil yang benar | *Placeholder* | *Placeholder* |
| WBT-DB-02 | Database | Menguji operasi CRUD untuk model User | Data user valid | Operasi Create, Read, Update, Delete berhasil dilakukan di database | *Placeholder* | *Placeholder* |
| WBT-DB-03 | Database | Menguji operasi CRUD untuk model Task | Data task valid, terhubung ke owner | Operasi Create, Read, Update, Delete berhasil dilakukan di database | *Placeholder* | *Placeholder* |
| WBT-AUTH-01 | Auth | Registrasi akun baru berhasil | `email="new@...", username="new", password="123"` | Status 200 OK, mengembalikan data user beserta ID | *Placeholder* | *Placeholder* |
| WBT-AUTH-02 | Auth | Registrasi dengan email yang sudah ada (duplikat) | `email` yang sudah ada di database | Status 400 Bad Request, pesan error "Email already registered" | *Placeholder* | *Placeholder* |
| WBT-AUTH-03 | Auth | Registrasi dengan input data kosong | `email="", username="", password=""` | Status 422 Unprocessable Entity (Validasi gagal) | *Placeholder* | *Placeholder* |
| WBT-AUTH-04 | Auth | Login berhasil | `email` valid, `password` valid | Status 200 OK, mengembalikan token JWT bertipe "bearer" | *Placeholder* | *Placeholder* |
| WBT-AUTH-05 | Auth | Login dengan password salah | `email` valid, `password` salah | Status 401 Unauthorized, pesan error "Incorrect email or password" | *Placeholder* | *Placeholder* |
| WBT-AUTH-06 | Auth | Login dengan user yang tidak terdaftar | `email` tidak terdaftar | Status 401 Unauthorized, pesan error "Incorrect email or password" | *Placeholder* | *Placeholder* |
| WBT-TASK-01 | Task | Menambah task baru berhasil | Token JWT valid, `title="Task A"`, `description="..."` | Status 200 OK, data task tersimpan | *Placeholder* | *Placeholder* |
| WBT-TASK-02 | Task | Menambah task tanpa title | Token JWT valid, `title` tidak disertakan | Status 422 Unprocessable Entity | *Placeholder* | *Placeholder* |
| WBT-TASK-03 | Task | Mengedit task yang sudah ada berhasil | Token JWT valid, Task ID valid, `title` baru | Status 200 OK, data task terupdate di sistem | *Placeholder* | *Placeholder* |
| WBT-TASK-04 | Task | Mengedit task yang tidak ditemukan | Token JWT valid, Task ID tidak valid (misal: 9999) | Status 404 Not Found | *Placeholder* | *Placeholder* |
| WBT-TASK-05 | Task | Menghapus task berhasil | Token JWT valid, Task ID valid | Status 200 OK, task terhapus dari sistem | *Placeholder* | *Placeholder* |
| WBT-TASK-06 | Task | Menghapus task yang tidak ditemukan | Token JWT valid, Task ID tidak valid | Status 404 Not Found | *Placeholder* | *Placeholder* |
| WBT-TASK-07 | Task | Mengubah status task menjadi selesai | Token JWT valid, Task ID valid, `is_completed=True` | Status 200 OK, nilai `is_completed` berubah menjadi true | *Placeholder* | *Placeholder* |

*Catatan: Actual Result dan Status akan diisi secara otomatis/manual setelah test runner dieksekusi.*
