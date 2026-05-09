# models/models.py
# This file defines all database tables using SQLAlchemy ORM
# Each class = one database table

from database.db import db
from datetime import datetime


# ─────────────────────────────────────────
# ADMIN MODEL
# Table: admins
# Purpose: Store admin login credentials
# ─────────────────────────────────────────
class Admin(db.Model):
    __tablename__ = 'admins'

    id       = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Admin {self.username}>'


# ─────────────────────────────────────────
# DOCTOR MODEL
# Table: doctors
# Purpose: Store doctor info
# ─────────────────────────────────────────
class Doctor(db.Model):
    __tablename__ = 'doctors'

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(150), nullable=False)
    schedule   = db.Column(db.String(100), nullable=False)

    # One doctor can have many appointments
    appointments = db.relationship('Appointment', backref='doctor', lazy=True)

    def __repr__(self):
        return f'<Doctor {self.name}>'


# ─────────────────────────────────────────
# PATIENT MODEL
# Table: patients
# Purpose: Store patient info
# ─────────────────────────────────────────
class Patient(db.Model):
    __tablename__ = 'patients'

    id    = db.Column(db.Integer, primary_key=True)
    name  = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(20),  nullable=False)

    def __repr__(self):
        return f'<Patient {self.name}>'


# ─────────────────────────────────────────
# APPOINTMENT MODEL
# Table: appointments
# Purpose: Store appointment bookings
# ─────────────────────────────────────────
class Appointment(db.Model):
    __tablename__ = 'appointments'

    id               = db.Column(db.Integer, primary_key=True)
    patient_name     = db.Column(db.String(150), nullable=False)
    phone            = db.Column(db.String(20),  nullable=False)
    doctor_id        = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    status           = db.Column(db.String(50), default='Pending')
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Appointment {self.patient_name} - {self.appointment_date}>'
