from pydantic_settings import BaseSettings
from pydantic import ConfigDict, model_validator
from typing import List, Optional


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", case_sensitive=True)
    
    PROJECT_NAME: str = "FastAPI CRUD"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database - can use DATABASE_URL or individual components
    DATABASE_URL: Optional[str] = None
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "admin"
    DB_HOST: str = "localhost"
    DB_PORT: str = "5432"
    DB_NAME: str = "fast_db"
    
    @model_validator(mode='after')
    def build_database_url(self):
        """Construct database URL from components if DATABASE_URL is not provided."""
        if not self.DATABASE_URL:
            # Construct URL from components
            if self.DB_PASSWORD:
                self.DATABASE_URL = f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
            else:
                # No password - might work with trust authentication or peer authentication
                self.DATABASE_URL = f"postgresql://{self.DB_USER}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        return self
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]


settings = Settings()

