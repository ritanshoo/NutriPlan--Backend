from fastapi import APIRouter, Depends, HTTPException, Query
from app.auth import get_current_user
from app.database import meal_plans_collection

router = APIRouter(prefix="/api/meal-plan", tags=["meal-plan"])

VALID_DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]


@router.get("")
async def get_meal_plan(
    mode: str = Query(None, regex="^(gym|no_gym)$"),
    user=Depends(get_current_user),
):
    if not mode:
        mode = user.get("mode", "gym")

    cursor = meal_plans_collection.find(
        {"mode": mode},
        {"_id": 0},
    )
    plans = await cursor.to_list(length=7)

    day_order = {d: i for i, d in enumerate(VALID_DAYS)}
    plans.sort(key=lambda p: day_order.get(p["day"], 0))

    return plans


@router.get("/{day}")
async def get_day_meal_plan(
    day: str,
    mode: str = Query(None, regex="^(gym|no_gym)$"),
    user=Depends(get_current_user),
):
    if day.lower() not in VALID_DAYS:
        raise HTTPException(status_code=400, detail=f"Invalid day. Must be one of: {', '.join(VALID_DAYS)}")

    if not mode:
        mode = user.get("mode", "gym")

    plan = await meal_plans_collection.find_one(
        {"mode": mode, "day": day.lower()},
        {"_id": 0},
    )
    if not plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")

    return plan
