from pydantic_settings import BaseSettings, SettingsConfigDict
#from pydantic import ConfigDict


class Settings(BaseSettings):
    database_hostname: str
    database_port: str
    database_password: str
    database_name: str
    database_username: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    firebase_credentials_path : str
    gemini_ai_api_key : str
    
    model_config = SettingsConfigDict(env_file= ".env", extra="ignore")
       # env_file = ".env"

settings = Settings()


