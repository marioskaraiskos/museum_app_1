#!/usr/bin/env python
"""
Admin User Setup Script
This script creates an initial admin user in the museum app database.
"""

import getpass
import os
import sys
from werkzeug.security import generate_password_hash

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from app import app, db, User, OFFICIAL_ADMIN_EMAIL

def create_admin():
    """Create an admin user in the database."""
    
    with app.app_context():
        # Create all tables first
        db.create_all()
        
        password = os.environ.get("ADMIN_PASSWORD")
        if not password:
            password = getpass.getpass("Official admin password: ")
        if len(password) < 12:
            print("ERROR: ADMIN_PASSWORD must be at least 12 characters.")
            return

        admin_user = User.query.filter_by(email=OFFICIAL_ADMIN_EMAIL).first()
        if admin_user:
            admin_user.username = "marioskaraiskos"
            admin_user.password = generate_password_hash(password)
            admin_user.is_admin = True
            db.session.commit()
            print("OK: Official admin password updated.")
            return

        admin_user = User(
            username="marioskaraiskos",
            email=OFFICIAL_ADMIN_EMAIL,
            password=generate_password_hash(password),
            is_admin=True,
        )
        
        try:
            db.session.add(admin_user)
            db.session.commit()
            print("OK: Official admin created.")
            print("   Username: marioskaraiskos")
            print(f"   Email: {OFFICIAL_ADMIN_EMAIL}")
        except Exception as e:
            db.session.rollback()
            print(f"ERROR: Error creating admin user: {e}")

if __name__ == "__main__":
    create_admin()
