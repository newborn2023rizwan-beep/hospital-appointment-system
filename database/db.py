# database/db.py
# This file creates the SQLAlchemy database instance
# We keep it separate to avoid circular imports

from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy object
# This will be imported by models and app.py
db = SQLAlchemy()
