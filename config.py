from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # LLM
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"

    # Nutrition APIs (optional)
    # nutritionix_app_id: str = ""
    # nutritionix_app_key: str = ""
    # usda_api_key: str = ""

    # Paths
    chroma_persist_dir: str = "./data/chroma_db"

    # Daily Goals
    daily_protein_goal_g: float = 70.0
    daily_calories_goal: float = 1500.0
    daily_carbs_goal_g: float = 200.0
    daily_fat_goal_g: float = 50.0

    # Server
    api_host: str = "0.0.0.0"
    api_port: int = 8000

@lru_cache
def get_settings() -> Settings:
    return Settings()