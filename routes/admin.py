# routes/admin.py
# Admin-only routes: Login, Dashboard, Manage Appointments

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database.db import db
from models.models import Admin, Doctor, Appointment
from functools import wraps

# Create Blueprint for admin routes
admin = Blueprint('admin', __name__, url_prefix='/admin')


# ─────────────────────────────────────────
# LOGIN REQUIRED DECORATOR
# Protects admin pages from public access
# ─────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if admin is logged in via session
        if 'admin_id' not in session:
            flash('Please login to access the admin panel.', 'warning')
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function


# ─────────────────────────────────────────
# ADMIN LOGIN
# URL: /admin/login
# ─────────────────────────────────────────
@admin.route('/login', methods=['GET', 'POST'])
def login():
    # If already logged in, go to dashboard
    if 'admin_id' in session:
        return redirect(url_for('admin.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        # Find admin by username
        admin_user = Admin.query.filter_by(username=username).first()

        # Check credentials (plain text for demo)
        if admin_user and admin_user.password == password:
            # Save admin info in session
            session['admin_id']   = admin_user.id
            session['admin_name'] = admin_user.username
            flash(f'Welcome back, {admin_user.username}!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('admin/login.html')


# ─────────────────────────────────────────
# ADMIN LOGOUT
# URL: /admin/logout
# ─────────────────────────────────────────
@admin.route('/logout')
def logout():
    session.pop('admin_id', None)
    session.pop('admin_name', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin.login'))


# ─────────────────────────────────────────
# ADMIN DASHBOARD
# URL: /admin/dashboard
# ─────────────────────────────────────────
@admin.route('/dashboard')
@login_required
def dashboard():
    # Count stats for dashboard cards
    total_appointments = Appointment.query.count()
    pending_count      = Appointment.query.filter_by(status='Pending').count()
    approved_count     = Appointment.query.filter_by(status='Approved').count()
    total_doctors      = Doctor.query.count()

    # Get all appointments with doctor info
    appointments = db.session.query(Appointment).join(Doctor).order_by(
        Appointment.created_at.desc()
    ).all()

    doctors = Doctor.query.all()

    return render_template(
        'admin/dashboard.html',
        total_appointments = total_appointments,
        pending_count      = pending_count,
        approved_count     = approved_count,
        total_doctors      = total_doctors,
        appointments       = appointments,
        doctors            = doctors
    )


# ─────────────────────────────────────────
# APPROVE APPOINTMENT
# URL: /admin/approve/<id>
# ─────────────────────────────────────────
@admin.route('/approve/<int:appointment_id>')
@login_required
def approve_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = 'Approved'
    db.session.commit()
    flash(f'Appointment #{appointment_id} approved.', 'success')
    return redirect(url_for('admin.dashboard'))


# ─────────────────────────────────────────
# CANCEL APPOINTMENT
# URL: /admin/cancel/<id>
# ─────────────────────────────────────────
@admin.route('/cancel/<int:appointment_id>')
@login_required
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = 'Cancelled'
    db.session.commit()
    flash(f'Appointment #{appointment_id} cancelled.', 'warning')
    return redirect(url_for('admin.dashboard'))


# ─────────────────────────────────────────
# DELETE APPOINTMENT
# URL: /admin/delete/<id>
# ─────────────────────────────────────────
@admin.route('/delete/<int:appointment_id>')
@login_required
def delete_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    db.session.delete(appointment)
    db.session.commit()
    flash(f'Appointment #{appointment_id} deleted.', 'danger')
    return redirect(url_for('admin.dashboard'))
