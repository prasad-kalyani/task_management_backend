from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # predefined variable model_config
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")
    # SettingsConfigDict: for knowing what we are configuring , means from where the config values(like DB_Connect,etc) are coming

    DB_CONNECTION: str
    SECRET_KEY: str
    ALGORITHM: str
    EXP_TIME: int

    MAIL_USERNAME: str = ""
    MAIL_PASSWORD: str = ""
    MAIL_FROM: str = ""
    MAIL_PORT: int = 587
    MAIL_SERVER: str = "smtp.gmail.com"
    MAIL_FROM_NAME: str = "Task Management App"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False


settings = Settings()

# whenever we require a DB_CONNECTION Value
# we can import settings object and just simply write ,
# settings.DB_CONNECTION