# routes/main.py
# Public-facing routes: Home page, Doctor list, Appointment booking

from flask import Blueprint, render_template, request, redirect, url_for, flash
from database.db import db
from models.models import Doctor, Appointment
from datetime import datetime

# Create a Blueprint named 'main'
# A Blueprint is like a mini-app inside Flask
main = Blueprint('main', __name__)


# ─────────────────────────────────────────
# HOME PAGE
# URL: /
# ─────────────────────────────────────────
@main.route('/')
def home():
    # Fetch all doctors to show on home page
    doctors = Doctor.query.all()
    return render_template('home.html', doctors=doctors)


# ─────────────────────────────────────────
# DOCTORS PAGE
# URL: /doctors
# ─────────────────────────────────────────
@main.route('/doctors')
def doctors():
    all_doctors = Doctor.query.all()
    return render_template('doctors.html', doctors=all_doctors)


# ─────────────────────────────────────────
# BOOK APPOINTMENT
# URL: /book/<doctor_id>  (GET = show form, POST = save data)
# ─────────────────────────────────────────
@main.route('/book/<int:doctor_id>', methods=['GET', 'POST'])
def book_appointment(doctor_id):
    # Find the doctor by ID, or return 404 if not found
    doctor = Doctor.query.get_or_404(doctor_id)

    if request.method == 'POST':
        # Get form data
        patient_name     = request.form.get('patient_name', '').strip()
        phone            = request.form.get('phone', '').strip()
        appointment_date = request.form.get('appointment_date', '')

        # Basic validation
        if not patient_name or not phone or not appointment_date:
            flash('Please fill in all fields.', 'danger')
            return render_template('book_appointment.html', doctor=doctor)

        # Convert date string to Python date object
        try:
            appt_date = datetime.strptime(appointment_date, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format.', 'danger')
            return render_template('book_appointment.html', doctor=doctor)

        # Create new appointment record
        new_appointment = Appointment(
            patient_name     = patient_name,
            phone            = phone,
            doctor_id        = doctor_id,
            appointment_date = appt_date,
            status           = 'Pending'
        )

        # Save to database
        db.session.add(new_appointment)
        db.session.commit()

        # Redirect to confirmation page
        return redirect(url_for('main.confirmation', appointment_id=new_appointment.id))

    # GET request: show the booking form
    return render_template('book_appointment.html', doctor=doctor)


# ─────────────────────────────────────────
# CONFIRMATION PAGE
# URL: /confirmation/<appointment_id>
# ─────────────────────────────────────────
@main.route('/confirmation/<int:appointment_id>')
def confirmation(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    return render_template('confirmation.html', appointment=appointment)
