from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    lm_studio_url: str = "http://127.0.0.1:1234/v1"
settings = Settings()