from pydantic import BaseSettings


class Settings(BaseSettings):
    ENV: str = "local"
    FIREBASE_CREDENTIALS: str = ""  # path to service account json; set in env for production
    FIRESTORE_PROJECT: str = ""


settings = Settings()
