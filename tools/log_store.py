import json
from datetime import date
from pathlib import Path
from models.schemas import DailyLog, DailyGoals, NutritionData
from config import get_settings

settings = get_settings()
LOG_DIR = Path("data/logs")

def _log_path(log_date: date) -> Path:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    return LOG_DIR / f"{log_date.isoformat()}.json"

def load_log(log_date: date | None = None) -> DailyLog:
    log_date = log_date or date.today()
    path = _log_path(log_date)

    if path.exists():
        return DailyLog.model_validate(json.loads(path.read_text()))

    return DailyLog(
        log_date=log_date,
        goals=DailyGoals(
            protein_g=settings.daily_protein_goal_g,
            calories=settings.daily_calories_goal,
            carbs_g=settings.daily_carbs_goal_g,
            fat_g=settings.daily_fat_goal_g,
        ),
    )

def save_log(log: DailyLog) -> None:
    _log_path(log.log_date).write_text(log.model_dump_json(indent=2))

def append_entries(entries: list[NutritionData], log_date: date | None = None) -> DailyLog:
    log = load_log(log_date)
    log.entries.extend(entries)
    save_log(log)
    return log