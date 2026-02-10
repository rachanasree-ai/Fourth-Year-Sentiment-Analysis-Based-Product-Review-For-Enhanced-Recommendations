from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Default to a local user 'root' with no password for now, or use env vars
# User can change this string to match their MySQL setup
# Format: mysql+pymysql://<username>:<password>@<host>/<dbname>
# Use SQLite for easier local testing without a server
SQLALCHEMY_DATABASE_URL = "sqlite:///./ecommerce.db"

# connect_args={"check_same_thread": False} is needed only for SQLite
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
