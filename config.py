import os
import secrets

basedir = os.path.abspath(os.path.dirname(__file__))

# Render provides DATABASE_URL starting with postgres:// or postgresql://
# When given postgresql://, SQLAlchemy may try to load psycopg (psycopg v3).
# Explicitly specifying postgresql+psycopg2:// ensures it uses psycopg2-binary.
db_url = os.environ.get('DATABASE_URL')
if db_url:
    if db_url.startswith('postgres://'):
        db_url = db_url.replace('postgres://', 'postgresql+psycopg2://', 1)
    elif db_url.startswith('postgresql://'):
        db_url = db_url.replace('postgresql://', 'postgresql+psycopg2://', 1)

class Config:
    # Use environment secret key if provided, or generate a safe random token in development
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    SQLALCHEMY_DATABASE_URI = db_url or \
        'sqlite:///' + os.path.join(basedir, 'noun_exam.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    REMEMBER_COOKIE_SECURE = True
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = 'Lax'
    # Neon free tier sleeps when idle and closes old connections; test each
    # pooled connection before use and recycle them so students never see a
    # stale-connection 500 after a quiet period.
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 280,
    }
    # Exam settings
    DEFAULT_EXAM_DURATION = 30  # minutes