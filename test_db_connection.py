#!/usr/bin/env python3
"""
Simple script to test database connection.
Run this before running migrations to verify your database credentials are correct.
"""

import sys
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from app.core.config import settings

def test_connection():
    """Test database connection."""
    try:
        # Mask password in output
        db_url_display = settings.DATABASE_URL
        if '@' in db_url_display and ':' in db_url_display.split('@')[0]:
            # Hide password in display
            parts = db_url_display.split('@')
            user_pass = parts[0].split('://')[1]
            if ':' in user_pass:
                user = user_pass.split(':')[0]
                db_url_display = db_url_display.replace(user_pass, f"{user}:***")
        
        print(f"Attempting to connect to: {db_url_display}")
        print(f"Database: {settings.DB_NAME}")
        print(f"User: {settings.DB_USER}")
        print()
        
        engine = create_engine(settings.DATABASE_URL)
        
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            print(f"✓ Successfully connected to PostgreSQL!")
            print(f"  PostgreSQL version: {version.split(',')[0]}")
            print(f"✓ Connected to database '{settings.DB_NAME}'")
        
        return True
    except OperationalError as e:
        error_msg = str(e).lower()
        print(f"✗ Failed to connect to database")
        print(f"  Error: {str(e)}")
        print()
        
        if "password authentication failed" in error_msg:
            print("  Issue: Password authentication failed")
            print("  Solution:")
            print("    1. Check your DB_PASSWORD in .env file")
            print("    2. Verify your PostgreSQL user password")
            print("    3. If using trust authentication, leave DB_PASSWORD empty")
        elif "database" in error_msg and "does not exist" in error_msg:
            print(f"  Issue: Database '{settings.DB_NAME}' does not exist")
            print("  Solution:")
            print(f"    Create the database: CREATE DATABASE {settings.DB_NAME};")
        elif "could not connect" in error_msg or "connection refused" in error_msg:
            print("  Issue: Cannot connect to PostgreSQL server")
            print("  Solution:")
            print("    1. Check if PostgreSQL is running")
            print("    2. Verify DB_HOST and DB_PORT in .env")
            print("    3. On macOS: brew services list | grep postgresql")
        else:
            print("  Please check:")
            print("    - PostgreSQL is running")
            print("    - Database credentials in .env are correct")
            print(f"    - Database '{settings.DB_NAME}' exists")
        
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)

