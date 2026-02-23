# Import configuration tools from pydantic_settings library
from pydantic_settings import BaseSettings, SettingsConfigDict

# Create a Settings class that automatically loads configuration from environment variables
class Settings(BaseSettings):
    # Tell Pydantic to read settings from a .env file in the project root
    # extra="ignore" prevents errors if there are unexpected environment variables
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    # Database URL/connection string (loaded from .env or environment)
    DB_CONNECTION: str

    # Secret key for encrypting sensitive data like passwords and tokens
    SECRET_KEY: str

    # Algorithm used for encoding/decoding tokens (e.g., "HS256")
    ALGORITHM: str

    # Token expiration time in seconds (how long before a token expires)
    EXP_TIME: int


# Create one Settings instance to reuse everywhere in the app instead of creating new ones
settings = Settings()
