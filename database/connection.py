import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Load enviroment variables from .env
load_dotenv()

# Read the database URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not configured."
    )

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
)
# Create the session factory
SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=True,
)

