from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: str
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str

    MARKET_DATA_KEY: str
    PAYMENT_GATEWAY_SECRET: str
    SMS_TOKEN: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()