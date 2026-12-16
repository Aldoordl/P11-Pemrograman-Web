# Praktikum Pemrograman Web P11 - Ruang Member (Starter Kit)

Proyek Django paling minimalis khusus mempelajari inti Autentikasi: Register, Login, Session, `@login_required`, dan Logout.

## Cara Menjalankan
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 3 File yang Kamu Isi di Kelas
1. `myproject/settings.py` (Langkah 1: `LOGIN_URL = 'login'`)
2. `akun/views.py` (Langkah 2A: `daftar` & `masuk`, Langkah 2B: `dashboard` & `keluar`)
3. `akun/urls.py` (Langkah 3: 4 baris `path()`)
