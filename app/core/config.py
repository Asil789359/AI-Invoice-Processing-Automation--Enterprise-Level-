from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:pass@localhost/invoices"
    REDIS_URL: str = "redis://localhost:6379/0"
    OPENAI_API_KEY: str
    SECRET_KEY: str = "your-secret-key-change-me"
    ALLOWED_HOSTS: List[str] = ["http://localhost:3000", "http://