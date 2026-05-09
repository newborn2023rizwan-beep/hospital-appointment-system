import os

class Config:
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:rizwan123@localhost/hospital_appoinment_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session Secret Key
    SECRET_KEY = 'hospital_secret_key_2024'
