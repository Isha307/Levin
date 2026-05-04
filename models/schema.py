from __future__ import annotations
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field

class FoodItem(BaseModel):
    name: str
    quantity: float
    unit: str
    raw_text: str
    confidence: float = 1.0

class NutritionData(BaseModel):
    food_name: str
    quantity: float
    unit: str
    calories: float = 0.0
    protein_g: float = 0.0
    carbs_g: float = 0.0
    fat_g: float = 0.0
    fiber_g: float = 0.0
    source: str = "estimated"

class DailyGoals(BaseModel):
    protein_g: float = 70.0
    calories: float = 1500.0
    carbs_g: float = 200.0
    fat_g: float = 50.0

class DailyLog(BaseModel):
    log_date: date = Field(default_factory=date.today)
    entries: list[NutritionData] = Field(default_factory=list)
    goals: DailyGoals = Field(default_factory=DailyGoals)

    @property
    def totals(self) -> dict:
        return {
            "calories": round(sum(e.calories for e in self.entries), 1),
            "protein_g": round(sum(e.protein_g for e in self.entries), 1),
            "carbs_g": round(sum(e.carbs_g for e in self.entries), 1),
            "fat_g": round(sum(e.fat_g for e in self.entries), 1),
        }

    @property
    def remaining(self) -> dict:
        t = self.totals
        return {k: round(getattr(self.goals, k) - v, 1) for k, v in t.items()}

class LevinState(BaseModel):
    user_message: str = ""
    session_id: str = "default"
    extracted_items: list[FoodItem] = Field(default_factory=list)
    ambiguous_items: list[str] = Field(default_factory=list)
    resolved_nutrition: list[NutritionData] = Field(default_factory=list)
    awaiting_clarification: bool = False
    clarification_question: str = ""
    clarification_context: dict = Field(default_factory=dict)
    daily_log: Optional[DailyLog] = None
    response_message: str = ""
    error: Optional[str] = None
    next_node: str = ""