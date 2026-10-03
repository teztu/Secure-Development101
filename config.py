# Leser alle innstillinger fra .env (mønster: lærerens config.py).
# Nytt for Task 1: USER_JWT_*, SMTP_* og MFA_*.

from pydantic_settings import BaseSettings
from sqlalchemy.engine.url import URL
from pydantic import SecretStr


class Settings(BaseSettings):
    # JWT
    ADMIN_JWT_SECRET: str
    USER_JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ADMIN_JWT_EXPIRE_DAYS: int = 1
    USER_JWT_EXPIRE_DAYS: int = 1

    # Postgres
    POSTGRES_USER: str
    POSTGRES_PASSWORD: SecretStr
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432

    # SMTP (Ethereal)
    SMTP_HOST: str = "smtp.ethereal.email"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str
    SMTP_PASSWORD: SecretStr

    # MFA
    MFA_CODE_EXPIRE_MINUTES: int = 5
    MFA_MAX_ATTEMPTS: int = 5

    def get_postgres_url(self, HOST: str = None, PORT: int = None) -> URL:
        # postgresql+psycopg2://<user>:<password>@<host>:<port>/<database>
        return URL.create(
            drivername="postgresql+psycopg2",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD.get_secret_value(),
            host=HOST if HOST is not None else self.POSTGRES_HOST,
            port=PORT if PORT is not None else self.POSTGRES_PORT,
            database=self.POSTGRES_DB
        )

    class Config:
        env_file = ".env"
