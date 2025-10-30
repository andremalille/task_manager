from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Settings class
    """
    DATABASE_URL: str
    JWT_SECRET_KEY: str
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ENVIRONMENT: str = 'development'
    FIRST_ADMIN_USERNAME: str
    FIRST_ADMIN_EMAIL: str
    FIRST_ADMIN_PASSWORD: str

    class Config:
        env_file = '.env'


settings = Settings()
