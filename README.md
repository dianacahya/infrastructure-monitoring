# DianaDevs - Infrastructure Monitoring System
### Sistem Monitoring Server & Infrastruktur
**Framework:** Django | **Database:** MySQL | **UAS PBO Lanjut**

---

## 🚀 Cara Setup & Menjalankan

### 1. Install Python & Dependencies
```bash
pip install django mysqlclient pillow
```
> Jika mysqlclient error, coba: `pip install PyMySQL`

### 2. Setup Database MySQL
Buka MySQL / phpMyAdmin, jalankan:
```sql
CREATE DATABASE dianadevs_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
Atau jalankan file: `mysql -u root -p < setup_database.sql`

### 3. Konfigurasi Database
Edit file `dianadevs/settings.py`, sesuaikan bagian ini:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'dianadevs_db',
        'USER': 'root',       # ganti sesuai user MySQL kamu
        'PASSWORD': '',        # ganti sesuai password MySQL kamu
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

> Jika pakai PyMySQL (bukan mysqlclient), tambahkan di `dianadevs/__init__.py`:
> ```python
> import pymysql
> pymysql.install_as_MySQLdb()
> ```

### 4. Jalankan Migrasi
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Buat Superuser (Admin)
```bash
python manage.py createsuperuser
```
Isi username, email, password sesuai keinginan.

### 6. Jalankan Server
```bash
python manage.py runserver
```

### 7. Buka Aplikasi
- **Aplikasi:** http://127.0.0.1:8000
- **Admin Django:** http://127.0.0.1:8000/admin

---

## 📋 Fitur Aplikasi
| Fitur | Deskripsi |
|---|---|
| 🖥️ Dashboard | Ringkasan status server, uptime, incident, alert |
| 🗄️ Manajemen Server | CRUD server: nama, IP, tipe, OS, spesifikasi, lokasi |
| 📋 Incident Log | Catat, tangani, dan selesaikan insiden |
| 🔔 Alert | Buat dan kelola notifikasi/peringatan sistem |
| 📅 On-Call Schedule | Jadwal siaga tim engineer |
| 👥 Manajemen User | Daftar user, role (Admin/Engineer/Viewer) |

## 🗂️ Struktur Proyek
```
dianadevs/
├── dianadevs/          # Settings, URLs utama
├── monitoring/         # App utama: server, incident, alert, oncall
├── accounts/           # App autentikasi dan profil user
├── templates/          # HTML templates (dark UI)
├── static/             # CSS, JS
├── setup_database.sql  # Script SQL setup database
└── manage.py
```

## 🔑 Akun Default
Buat sendiri via `createsuperuser`, lalu login ke `/accounts/login/`

---

*DianaDevs © 2026 - UAS Pemrograman Berorientasi Objek Lanjut*
