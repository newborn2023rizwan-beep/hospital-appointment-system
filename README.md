# 🏥 MediCare Hospital Appointment Management System

A beginner-friendly, professional-looking Hospital Appointment System built with **Python Flask**, **PostgreSQL**, and **Bootstrap 5**.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🏠 Home Page | Hero banner, department showcase, featured doctors |
| 👨‍⚕️ Doctor Listing | Cards with department, visiting schedule, Book button |
| 📅 Appointment Booking | Patient form → saves to PostgreSQL → confirmation page |
| 🔐 Admin Login | Session-based auth, show/hide password |
| 📊 Admin Dashboard | Stats cards, appointments table, doctor list, live search |
| ✅ Approve / Cancel / Delete | One-click appointment management |

---

## 🗂️ Project Structure

```
hospital_appointment_system/
├── app.py                    ← Flask app entry point + auto seed data
├── config.py                 ← DB URI & secret key
├── requirements.txt          ← Python dependencies
├── setup.sql                 ← PostgreSQL schema + demo data
├── .env                      ← Environment variables
├── README.md                 ← This file
│
├── database/
│   ├── __init__.py
│   └── db.py                 ← SQLAlchemy instance
│
├── models/
│   ├── __init__.py
│   └── models.py             ← Admin, Doctor, Patient, Appointment
│
├── routes/
│   ├── __init__.py
│   ├── main.py               ← Public routes (home, doctors, booking)
│   └── admin.py              ← Admin routes (login, dashboard, CRUD)
│
├── templates/
│   ├── base.html             ← Shared navbar + footer layout
│   ├── home.html             ← Landing page
│   ├── doctors.html          ← Doctor listing page
│   ├── book_appointment.html ← Booking form
│   ├── confirmation.html     ← Booking success page
│   └── admin/
│       ├── login.html        ← Admin login (split-screen)
│       └── dashboard.html    ← Admin dashboard (sidebar layout)
│
└── static/
    ├── css/
    │   └── custom.css        ← Extra styles, print, animations
    └── js/
        └── main.js           ← Auto-dismiss alerts, loading states
```

---

## 🚀 Quick Start

### Step 1 — Clone / Open in PyCharm
Open the `hospital_appointment_system/` folder in PyCharm as a project.

### Step 2 — Create a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Create the PostgreSQL database
Open **pgAdmin** or run in a terminal:
```bash
psql -U postgres -c "CREATE DATABASE hospital_appoinment_db;"
```

### Step 5 — (Optional) Run the SQL setup script
This creates all tables and inserts demo data manually:
```bash
psql -U postgres -d hospital_appoinment_db -f setup.sql
```
> **Note:** You can skip this step — `app.py` auto-creates tables and seeds data on first run.

### Step 6 — Run the Flask app
```bash
python app.py
```

### Step 7 — Open in browser
```
http://127.0.0.1:5000/
```

---

## 🔑 Admin Credentials

| Username | Password |
|---|---|
| `admin` | `admin123` |
| `manager` | `manager123` |
| `superadmin` | `super123` |
| `hospitaladmin` | `hospital123` |

Admin login URL: `http://127.0.0.1:5000/admin/login`

---

## 🗃️ Database Tables

| Table | Columns |
|---|---|
| `admins` | id, username, password |
| `doctors` | id, name, department, schedule |
| `patients` | id, name, phone |
| `appointments` | id, patient_name, phone, doctor_id, appointment_date, status, created_at |

---

## 🌐 URL Routes

### Public
| URL | Description |
|---|---|
| `/` | Home page |
| `/doctors` | All doctors |
| `/book/<doctor_id>` | Book appointment (GET = form, POST = save) |
| `/confirmation/<id>` | Booking confirmation |

### Admin (login required)
| URL | Description |
|---|---|
| `/admin/login` | Admin login |
| `/admin/logout` | Logout |
| `/admin/dashboard` | Main dashboard |
| `/admin/approve/<id>` | Approve appointment |
| `/admin/cancel/<id>` | Cancel appointment |
| `/admin/delete/<id>` | Delete appointment |

---

## ⚙️ Environment Variables (`.env`)

```
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=hospital_secret_key_2024_change_in_production
DATABASE_URL=postgresql://postgres:rizwan123@localhost/hospital_appoinment_db
```

---

## 📦 Dependencies (`requirements.txt`)

```
Flask==3.0.3
Flask-SQLAlchemy==3.1.1
psycopg2-binary==2.9.9
Flask-Login==0.6.3
Werkzeug==3.0.3
python-dotenv==1.0.1
```

---

## 🛡️ Security Notes (for beginners)

- Passwords are stored as **plain text** — fine for demo. In production, use `werkzeug.security.generate_password_hash`.
- The `SECRET_KEY` should be a long random string in production.
- Always use environment variables (`.env`) — never hardcode credentials.
- Add CSRF protection with `Flask-WTF` for production forms.

---

## 🎨 Tech Stack

- **Backend:** Python 3.x + Flask 3
- **Database:** PostgreSQL + SQLAlchemy ORM
- **Frontend:** HTML5 + Bootstrap 5.3 + Bootstrap Icons
- **Fonts:** Google Fonts (Nunito, Playfair Display)
- **IDE:** PyCharm (recommended)

---

## 📸 Pages Overview

| Page | Style |
|---|---|
| Home | Gradient hero, department grid, doctor cards, CTA |
| Doctors | Page header, detailed doctor cards with booking |
| Book Appointment | Split layout — doctor info sidebar + form |
| Confirmation | Animated success card with all booking details |
| Admin Login | Split-screen with stats panel + form |
| Admin Dashboard | Fixed sidebar, stat cards, table with live search |

---

*Built as a demo/learning project. Ready to extend for real-world use.*
