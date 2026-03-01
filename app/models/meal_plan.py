from typing import Literal
from pydantic import BaseModel


class MealDetail(BaseModel):
    title: str
    items: str
    portions: str
    calories: int
    protein: int
    carbs: int
    fat: int


class DayMeals(BaseModel):
    breakfast: MealDetail
    lunch: MealDetail
    snack: MealDetail
    dinner: MealDetail


class MealPlan(BaseModel):
    mode: Literal["gym", "no_gym"]
    day: str
    meals: DayMeals
    total_calories: int
    total_protein: int
