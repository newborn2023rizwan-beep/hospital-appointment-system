# app.py
# This is the main entry point of the Flask application.
# Run this file to start the server: python app.py

from flask import Flask
from config import Config
from database.db import db
from models.models import Admin, Doctor, Patient, Appointment
from routes.main import main
from routes.admin import admin


def create_app():
    """
    Application Factory Pattern:
    Creates and configures the Flask app.
    This pattern makes the app easier to test and extend.
    """
    app = Flask(__name__)

    # Load configuration from config.py
    app.config.from_object(Config)

    # Initialize SQLAlchemy with this Flask app
    db.init_app(app)

    # Register Blueprints (route groups)
    app.register_blueprint(main)    # Public routes: /, /doctors, /book
    app.register_blueprint(admin)   # Admin routes: /admin/login, /admin/dashboard

    # Create all database tables if they don't exist
    with app.app_context():
        db.create_all()
        seed_data()  # Insert demo data if tables are empty

    return app


def seed_data():
    """
    Insert demo/sample data into the database.
    This runs only if the tables are empty.
    """
    # Seed Admins
    if Admin.query.count() == 0:
        admins = [
            Admin(username='admin',        password='admin123'),
            Admin(username='manager',      password='manager123'),
            Admin(username='superadmin',   password='super123'),
            Admin(username='hospitaladmin',password='hospital123'),
        ]
        db.session.add_all(admins)

    # Seed Doctors
    if Doctor.query.count() == 0:
        doctors = [
            Doctor(name='Dr. Rahim Ahmed',  department='Cardiology',   schedule='5PM - 8PM'),
            Doctor(name='Dr. Nusrat Jahan', department='Dermatology',  schedule='10AM - 1PM'),
            Doctor(name='Dr. Hasan Ali',    department='Neurology',    schedule='2PM - 6PM'),
            Doctor(name='Dr. Tanvir Islam', department='Orthopedics',  schedule='7PM - 10PM'),
        ]
        db.session.add_all(doctors)

    # Seed Patients
    if Patient.query.count() == 0:
        patients = [
            Patient(name='Rizwan Ahmed',  phone='01711223344'),
            Patient(name='Karim Uddin',   phone='01822334455'),
            Patient(name='Nusrat Islam',  phone='01933445566'),
            Patient(name='Sadia Khan',    phone='01644556677'),
        ]
        db.session.add_all(patients)

    db.session.commit()

    # Seed Appointments (needs doctor IDs, so runs after doctors are committed)
    if Appointment.query.count() == 0:
        from datetime import date
        appointments = [
            Appointment(patient_name='Rizwan Ahmed',  phone='01711223344', doctor_id=1, appointment_date=date(2026, 5, 10), status='Pending'),
            Appointment(patient_name='Karim Uddin',   phone='01822334455', doctor_id=2, appointment_date=date(2026, 5, 11), status='Approved'),
            Appointment(patient_name='Nusrat Islam',  phone='01933445566', doctor_id=3, appointment_date=date(2026, 5, 12), status='Completed'),
            Appointment(patient_name='Sadia Khan',    phone='01644556677', doctor_id=1, appointment_date=date(2026, 5, 13), status='Cancelled'),
        ]
        db.session.add_all(appointments)
        db.session.commit()


# Run the app
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
