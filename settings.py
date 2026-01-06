from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASS: str = "skPOSTGRES@23"
    DB_NAME: str = "postgres"

    @property
    def database_url(self) -> str:
        from urllib.parse import quote_plus
        return f"postgresql+asyncpg://{quote_plus(self.DB_USER)}:{quote_plus(self.DB_PASS)}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        import os
        env_file = os.path.join(os.path.dirname(__file__), ".env")

settings = Settings()
