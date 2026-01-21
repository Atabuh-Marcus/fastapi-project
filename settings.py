from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="FastAPI")
    debug: bool = False

    
    #db_host: str
    #db_port: int
    #db_name: str
    #db_user: str
    #db_password: str
    database_url: str
    secret_key: str

    #class Config:
    #env_file = ".env"
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"   #allow unused env vars
    )

settings = Settings()
