import os
from typing import Optional

class Settings:
    """Application settings from environment variables."""
    
    APP_ENV: str = os.getenv('APP_ENV', 'development')
    APP_NAME: str = os.getenv('APP_NAME', 'SARASA Medical AI')
    APP_VERSION: str = os.getenv('APP_VERSION', '0.0.1')
    
    LLM_PROVIDER: str = os.getenv('LLM_PROVIDER', 'local')
    LLM_MODEL_NAME: str = os.getenv('LLM_MODEL_NAME', 'llama2')
    
    DATABASE_URL: Optional[str] = os.getenv('DATABASE_URL')
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')

settings = Settings()
