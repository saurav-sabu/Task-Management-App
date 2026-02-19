# Import BaseSettings and SettingsConfigDict from pydantic_settings for configuration management
from pydantic_settings import BaseSettings, SettingsConfigDict

# Define Settings class that inherits from BaseSettings for environment variable management
class Settings(BaseSettings):
    # Configure Pydantic to load environment variables from .env file
    # extra="ignore" means any extra environment variables will be ignored
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    # Database connection string - will be loaded from .env file or environment
    DB_CONNECTION: str


# Create a singleton instance of Settings to be used throughout the application
settings = Settings()
