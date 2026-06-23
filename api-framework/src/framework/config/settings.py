from functools import lru_cache

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    base_url: str = Field(default="https://restful-booker.herokuapp.com", alias="BASE_URL")
    api_timeout: float = Field(default=10.0, alias="API_TIMEOUT")
    admin_username: str = Field(default="admin", alias="ADMIN_USERNAME")
    admin_password: str = Field(default="password123", alias="ADMIN_PASSWORD")
    environment: str = Field(default="local", alias="ENVIRONMENT")
    report_path: str = Field(default="reports", alias="REPORT_PATH")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", populate_by_name=True)


@lru_cache
def get_settings() -> Settings:
    return Settings()
