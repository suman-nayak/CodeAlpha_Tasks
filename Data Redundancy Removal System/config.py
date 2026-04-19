import os

class Config:
    # We are switching this back to SQLite to view your locally saved test data!
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///redundancy_system.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False