from typing import Optional
from pydantic import BaseModel


class WeeklySummary(BaseModel):
    week_start: str
    week_end: str
    meals_completed_count: int
    meals_total: int
    completion_pct: float
    avg_weight: Optional[float]
    avg_water: Optional[float]
    streak_days: int
    notes: list[str]
