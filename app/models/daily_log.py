from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class MealsCompleted(BaseModel):
    breakfast: bool = False
    lunch: bool = False
    snack: bool = False
    dinner: bool = False


class DailyLogCreate(BaseModel):
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    meals_completed: MealsCompleted = MealsCompleted()
    weight: Optional[float] = None
    water_glasses: Optional[int] = Field(None, ge=0, le=8)
    note: Optional[str] = Field(None, max_length=200)
    is_completed: bool = False


class DailyLogResponse(BaseModel):
    id: str
    user_id: str
    date: str
    meals_completed: MealsCompleted
    weight: Optional[float]
    water_glasses: Optional[int]
    note: Optional[str]
    is_completed: bool
    created_at: datetime
