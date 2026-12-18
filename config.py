import os

class Config:
    SECRET_KEY=os.environ.get('FLASK_SECRET_KEY','local-development-key-change-me')
    SESSION_COOKIE_HTTPONLY=True
    SESSION_COOKIE_SAMESITE='Lax'
    SESSION_COOKIE_SECURE=os.environ.get('FLASK_ENV')=='production'
