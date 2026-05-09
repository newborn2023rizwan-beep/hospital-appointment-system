-- ================================================================
-- MediCare Hospital — PostgreSQL Setup Script
-- Database: hospital_appoinment_db
-- Run this ONCE to create the database and seed demo data.
-- ================================================================

-- Step 1: Create the database (run as postgres superuser)
-- psql -U postgres -c "CREATE DATABASE hospital_appoinment_db;"

-- Step 2: Connect and run the rest
-- psql -U postgres -d hospital_appoinment_db -f setup.sql

-- ────────────────────────────────────────────
-- DROP TABLES (clean slate on re-run)
-- ────────────────────────────────────────────
DROP TABLE IF EXISTS appointments CASCADE;
DROP TABLE IF EXISTS patients     CASCADE;
DROP TABLE IF EXISTS doctors      CASCADE;
DROP TABLE IF EXISTS admins       CASCADE;

-- ────────────────────────────────────────────
-- TABLE: admins
-- ────────────────────────────────────────────
CREATE TABLE admins (
    id       SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(200)        NOT NULL
);

-- ────────────────────────────────────────────
-- TABLE: doctors
-- ────────────────────────────────────────────
CREATE TABLE doctors (
    id         SERIAL PRIMARY KEY,
    name       VARCHAR(150) NOT NULL,
    department VARCHAR(150) NOT NULL,
    schedule   VARCHAR(100) NOT NULL
);

-- ────────────────────────────────────────────
-- TABLE: patients
-- ────────────────────────────────────────────
CREATE TABLE patients (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(150) NOT NULL,
    phone VARCHAR(20)  NOT NULL
);

-- ────────────────────────────────────────────
-- TABLE: appointments
-- ────────────────────────────────────────────
CREATE TABLE appointments (
    id               SERIAL PRIMARY KEY,
    patient_name     VARCHAR(150) NOT NULL,
    phone            VARCHAR(20)  NOT NULL,
    doctor_id        INTEGER      NOT NULL REFERENCES doctors(id) ON DELETE CASCADE,
    appointment_date DATE         NOT NULL,
    status           VARCHAR(50)  DEFAULT 'Pending',
    created_at       TIMESTAMP    DEFAULT NOW()
);

-- ────────────────────────────────────────────
-- SEED DATA: admins
-- ────────────────────────────────────────────
INSERT INTO admins (username, password) VALUES
('admin',        'admin123'),
('manager',      'manager123'),
('superadmin',   'super123'),
('hospitaladmin','hospital123');

-- ────────────────────────────────────────────
-- SEED DATA: doctors
-- ────────────────────────────────────────────
INSERT INTO doctors (name, department, schedule) VALUES
('Dr. Rahim Ahmed',  'Cardiology',  '5PM - 8PM'),
('Dr. Nusrat Jahan', 'Dermatology', '10AM - 1PM'),
('Dr. Hasan Ali',    'Neurology',   '2PM - 6PM'),
('Dr. Tanvir Islam', 'Orthopedics', '7PM - 10PM');

-- ────────────────────────────────────────────
-- SEED DATA: patients
-- ────────────────────────────────────────────
INSERT INTO patients (name, phone) VALUES
('Rizwan Ahmed', '01711223344'),
('Karim Uddin',  '01822334455'),
('Nusrat Islam', '01933445566'),
('Sadia Khan',   '01644556677');

-- ────────────────────────────────────────────
-- SEED DATA: appointments
-- ────────────────────────────────────────────
INSERT INTO appointments (patient_name, phone, doctor_id, appointment_date, status) VALUES
('Rizwan Ahmed', '01711223344', 1, '2026-05-10', 'Pending'),
('Karim Uddin',  '01822334455', 2, '2026-05-11', 'Approved'),
('Nusrat Islam', '01933445566', 3, '2026-05-12', 'Completed'),
('Sadia Khan',   '01644556677', 1, '2026-05-13', 'Cancelled');

-- ────────────────────────────────────────────
-- VERIFY
-- ────────────────────────────────────────────
SELECT 'admins'       AS table_name, COUNT(*) AS rows FROM admins
UNION ALL
SELECT 'doctors',      COUNT(*) FROM doctors
UNION ALL
SELECT 'patients',     COUNT(*) FROM patients
UNION ALL
SELECT 'appointments', COUNT(*) FROM appointments;
