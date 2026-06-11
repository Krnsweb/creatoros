from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    JWT_SECRET: str
    JWT_EXPIRY_MINUTES: int = 60 * 24

    DATABASE_URL: str


settings = Settings()