from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    BOT_TOKEN: SecretStr
    GEMINI_API_KEYS: list[str]
    ALLOWED_USERS: list[int] = []
    GEMINI_BASE_URL: str | None = None
    DEFAULT_MODEL: str = 'gemini-2.5-flash'

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )
    
settings = Settings() #type: ignore