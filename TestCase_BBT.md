# Black Box Testing (BBT) Test Cases

**Target Application**: Student Task Manager (Frontend - React UI)
**Testing Framework**: Selenium WebDriver

| ID | Modul | Tujuan Pengujian | Action / Input Data | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| BBT-AUTH-01 | Register | Mendaftar akun baru dengan sukses | Mengisi form dengan email unik, username, password, lalu klik Register | Dialihkan (redirect) ke halaman login atau dashboard | *Placeholder* | *Placeholder* |
| BBT-AUTH-02 | Register | Mendaftar dengan email yang sudah digunakan | Mengisi form dengan email yang sama dengan data yang sudah ada | Muncul pesan error "already registered" atau "exists" di UI | *Placeholder* | *Placeholder* |
| BBT-AUTH-03 | Register | Mendaftar dengan form kosong | Membiarkan form kosong, klik Register | Tetap di halaman register, mungkin muncul pesan validasi HTML5 | *Placeholder* | *Placeholder* |
| BBT-AUTH-04 | Login | Login dengan kredensial benar | Mengisi email valid dan password benar, lalu klik Login | Dialihkan ke halaman Tasks/Dashboard | *Placeholder* | *Placeholder* |
| BBT-AUTH-05 | Login | Login dengan password salah | Mengisi email valid dan password salah | Muncul pesan error "incorrect" atau "invalid" di UI | *Placeholder* | *Placeholder* |
| BBT-AUTH-06 | Login | Login dengan email tidak terdaftar | Mengisi email acak/tidak terdaftar | Muncul pesan error "incorrect" atau "invalid" di UI | *Placeholder* | *Placeholder* |
| BBT-TASK-01 | Task | Menambah task baru melalui UI | Mengisi title & description, klik "Add Task" | Task baru muncul di daftar task (Task List) di UI | *Placeholder* | *Placeholder* |
| BBT-TASK-02 | Task | Mengedit task melalui UI | Klik Edit pada task, ubah title, klik Save | Title task berubah di UI, dan task dengan title lama hilang | *Placeholder* | *Placeholder* |
| BBT-TASK-03 | Task | Menghapus task melalui UI | Klik Delete pada sebuah task | Task tersebut hilang dari daftar di UI | *Placeholder* | *Placeholder* |
| BBT-TASK-04 | Task | Menandai task selesai | Mengklik checkbox pada sebuah task | Status task berubah (misal teks tercoret) tanpa error aplikasi | *Placeholder* | *Placeholder* |
| BBT-SESS-01 | Session | Melakukan logout | Klik tombol Logout di halaman tasks | Dialihkan kembali ke halaman Login | *Placeholder* | *Placeholder* |

*Catatan: Actual Result dan Status akan diisi secara otomatis/manual setelah automated test runner (Selenium) dieksekusi.*
