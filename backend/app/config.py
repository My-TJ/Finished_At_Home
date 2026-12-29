from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    mongo_url: str = "mongodb://localhost:27017/?replicaSet=rs0"
    mongo_db: str = "finished_at_home"
    secret_key: str # no default: the app must refuse to start without it
    access_minutes: int = 30
    refresh_days: int = 30

settings = Settings(secret_key="351e5a3f35d3ed4184b705020ea21a21416f55a65a593a93b81e8636f4eea653")