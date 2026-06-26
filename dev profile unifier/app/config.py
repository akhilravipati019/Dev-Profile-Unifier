from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    supabase_url: str
    supabase_key: str
    github_token: str
    stackexchange_key: str
    gemini_api_key: str

    class Config:
        env_file = ".env"

settings = Settings()
