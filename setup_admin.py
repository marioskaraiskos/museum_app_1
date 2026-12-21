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

from app import app, db, User

def create_admin():
    """Create an admin user in the database."""
    
    with app.app_context():
        # Create all tables first
        db.create_all()
        
        official_email = "marioskaraiskosbusiness@gmail.com"
        admin_user = User.query.filter_by(email=official_email).first()
        password = os.environ.get("ADMIN_PASSWORD")
        if not password:
            password = getpass.getpass("Official admin password: ")
        if len(password) < 12:
            print("❌ ADMIN_PASSWORD must be at least 12 characters.")
            return

        if admin_user:
            admin_user.is_admin = True
            admin_user.password = generate_password_hash(password)
            db.session.commit()
            print("✅ Official admin account updated.")
            return

        admin_user = User(
            username="marioskaraiskos",
            email=official_email,
            password=generate_password_hash(password),
            is_admin=True,
        )
        
        try:
            db.session.add(admin_user)
            db.session.commit()
            print("✅ Official admin account created.")
            print(f"   Username: {admin_user.username}")
            print(f"   Email: {admin_user.email}")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error creating admin user: {e}")

if __name__ == "__main__":
    create_admin()
