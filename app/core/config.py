from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost/qa_db"
    test_database_url: str = "postgresql://user:password@localhost/qa_test_db"

    class Config:
        env_file = ".env"

settings = Settings()