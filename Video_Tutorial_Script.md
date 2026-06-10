# Video Tutorial Script: Automated Testing Student Task Manager

**Target Durasi**: 5 - 10 Menit

---

## 1. Pembukaan & Deskripsi Sistem (1 Menit)
*(Visual: Tampilkan layar yang menunjukkan repository / dashboard aplikasi)*

**Narasi**:
"Halo, nama saya [Nama Anda], NIM [NIM Anda]. Pada video kali ini, saya akan mempresentasikan hasil implementasi Automated Testing untuk project Full Stack Student Task Manager, sebagai pemenuhan tugas mata kuliah Pengujian Perangkat Lunak. 

Aplikasi ini menggunakan FastAPI, SQLAlchemy, dan SQLite untuk Backend, serta React dan Vite untuk Frontend. Fitur utamanya mencakup autentikasi user (Register & Login dengan JWT) serta manajemen tugas (CRUD Task). 

Pengujian yang saya lakukan terbagi menjadi dua bagian: White Box Testing untuk Backend menggunakan Pytest, dan Black Box Testing untuk Frontend menggunakan Selenium WebDriver."

---

## 2. Cara Menjalankan Aplikasi (1 Menit)
*(Visual: Buka terminal, tunjukkan proses running backend dan frontend secara side-by-side)*

**Narasi**:
"Sebelum menjalankan test, mari kita lihat cara menjalankan aplikasinya. 

Untuk backend, saya masuk ke folder `backend` dan menjalankan virtual environment, lalu mengetikkan perintah `uvicorn app.main:app --reload`. Ini akan menjalankan server FastAPI di port 8000.

Untuk frontend, saya membuka terminal baru, masuk ke folder `frontend`, dan menjalankan `npm run dev`. Aplikasi React akan berjalan di port 5173.

Aplikasi sekarang sudah berjalan dengan normal."

---

## 3. White Box Testing (WBT) - Backend (2-3 Menit)
*(Visual: Buka kode backend di IDE (test_auth.py, test_tasks.py), kemudian jalankan script test)*

**Narasi**:
"Sekarang, mari kita masuk ke White Box Testing. Saya menggunakan Pytest dan pytest-cov untuk menguji logika internal dari FastAPI backend. 

Saya telah membuat skenario pengujian untuk:
1. **Database**: Menguji koneksi dan fungsi dasar CRUD model User & Task.
2. **Authentication**: Menguji Register (sukses, email duplikat, data kosong) dan Login (sukses, password salah, user tidak ditemukan).
3. **Task Management**: Menguji penambahan task, validasi tanpa title, edit, hapus, dan perubahan status task.

Untuk menjalankan pengujian, saya sudah menyediakan script `run_tests.ps1` di dalam folder backend. Saya akan menjalankannya sekarang."

*(Visual: Jalankan `.\run_tests.ps1` di terminal backend. Tampilkan output coverage report)*

**Narasi**:
"Seperti yang bisa kita lihat, seluruh test case berhasil pass. Selain itu, laporan test coverage menunjukkan bahwa kita telah mencapai target minimal 80% coverage untuk source code backend. Ini membuktikan bahwa logic backend sudah divalidasi dengan baik."

---

## 4. Black Box Testing (BBT) - Frontend UI (2-3 Menit)
*(Visual: Buka folder `selenium_tests`, tunjukkan sekilas kode Page Object Model (POM), lalu jalankan script Selenium)*

**Narasi**:
"Selanjutnya adalah Black Box Testing. Pengujian ini berfokus pada fungsionalitas UI tanpa melihat kode internalnya. Saya menggunakan Selenium WebDriver dengan Python.

Untuk menjaga struktur kode test tetap rapi dan *maintainable*, saya mengimplementasikan metode Page Object Model (POM) yang memisahkan locator elemen UI dari logika test case.

Skenario yang diuji meliputi simulasi klik dan input teks secara otomatis untuk proses Register, Login, Tambah Task, Edit Task, Hapus Task, hingga Logout. 

Mari kita jalankan dengan script `run_ui_tests.ps1` di folder `selenium_tests`."

*(Visual: Jalankan script. Layar akan otomatis membuka browser Google Chrome, mengisi form secara cepat, dan menutupnya)*

**Narasi**:
"Browser Chrome terbuka secara otomatis dan Selenium mengeksekusi semua langkah pengujian, mulai dari registrasi user baru hingga manajemen task di dashboard. Semua UI flow berjalan sesuai *expected result* tanpa ada error fungsional di halaman web."

---

## 5. Penjelasan Hasil Pengujian & Kesimpulan (1 Menit)
*(Visual: Tampilkan file `TestCase_WBT.md` dan `TestCase_BBT.md` secara bergantian)*

**Narasi**:
"Seluruh hasil eksekusi ini telah saya dokumentasikan di dalam file `TestCase_WBT.md` dan `TestCase_BBT.md`. Dari hasil run yang kita lakukan barusan, status dari setiap test case tersebut adalah 'Passed'. 

**Kesimpulan**:
Implementasi Automated Testing ini membuktikan bahwa aplikasi Full Stack Student Task Manager telah berjalan dengan baik. White Box Testing menjamin stabilitas internal API dan database (mencapai target >80% coverage), sementara Black Box Testing memastikan bahwa fungsionalitas dari sisi antarmuka pengguna (UI) juga bekerja tanpa kendala.

Sekian presentasi dari saya, terima kasih."
