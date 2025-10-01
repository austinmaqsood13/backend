# app/core/config.py
import os
from dotenv import load_dotenv

load_dotenv()  # loads variables from .env

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL")

settings = Settings()
