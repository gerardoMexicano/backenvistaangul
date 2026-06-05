import os

class Settings:
    PROJECT_NAME: str = "FastAPI Hexagonal Architecture MVP"
    PORT: int = int(os.getenv("PORT", 5000))
    HOST: str = os.getenv("HOST", "127.0.0.1")
    CORS_ORIGINS: list[str] = [
        "http://localhost:4200",  # Angular default port
        "http://127.0.0.1:4200",
    ]

settings = Settings()
