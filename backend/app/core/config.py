from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    mongo_url: str = "mongodb+srv://shanastabong:admin1234@cluster0.yoenzdg.mongodb.net/"
    mongo_db: str = "finished_at_home-dev"
    secret_key: str = "7aVZa93EOMwtQldybE0yp9r_OtMXUCKcerMQN9e2e0XxRF7e52P24FKWLZrFosD0"
    access_minutes: int = 30
    refresh_days: int = 30


settings = Settings()
