-- ============================================================
-- DianaDevs - Database Setup Script
-- Jalankan di MySQL/MariaDB sebelum migrate
-- ============================================================

CREATE DATABASE IF NOT EXISTS dianadevs_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'dianadevs_user'@'localhost' IDENTIFIED BY 'dianadevs123';
GRANT ALL PRIVILEGES ON dianadevs_db.* TO 'dianadevs_user'@'localhost';
FLUSH PRIVILEGES;

-- Jika mau pakai root (lebih simple untuk lokal):
-- Cukup buat database-nya saja:
-- CREATE DATABASE dianadevs_db;
