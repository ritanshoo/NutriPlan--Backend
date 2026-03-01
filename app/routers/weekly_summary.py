from datetime import datetime, timedelta, date
from fastapi import APIRouter, Depends, Query
from app.auth import get_current_user
from app.database import daily_logs_collection

router = APIRouter(prefix="/api", tags=["weekly-summary"])


def get_week_bounds(ref_date: date):
    monday = ref_date - timedelta(days=ref_date.weekday())
    sunday = monday + timedelta(days=6)
    return monday, sunday


@router.get("/weekly-summary")
async def get_weekly_summary(
    week: str = Query("current"),
    user=Depends(get_current_user),
):
    user_id = str(user["_id"])

    if week == "current":
        ref = date.today()
    else:
        try:
            ref = date.fromisoformat(week)
        except ValueError:
            ref = date.today()

    monday, sunday = get_week_bounds(ref)
    start_str = monday.isoformat()
    end_str = sunday.isoformat()

    cursor = daily_logs_collection.find({
        "user_id": user_id,
        "date": {"$gte": start_str, "$lte": end_str},
    })
    logs = await cursor.to_list(length=7)

    meals_completed = 0
    meals_total = 28  # 4 meals x 7 days
    weights = []
    waters = []
    notes = []

    for log in logs:
        mc = log.get("meals_completed", {})
        for meal in ["breakfast", "lunch", "snack", "dinner"]:
            if mc.get(meal, False):
                meals_completed += 1

        if log.get("weight") is not None:
            weights.append(log["weight"])
        if log.get("water_glasses") is not None:
            waters.append(log["water_glasses"])
        if log.get("note"):
            notes.append(log["note"])

    completion_pct = round((meals_completed / meals_total) * 100, 1) if meals_total > 0 else 0
    avg_weight = round(sum(weights) / len(weights), 1) if weights else None
    avg_water = round(sum(waters) / len(waters), 1) if waters else None

    # Compute streak from daily_logs
    streak = await compute_streak(user_id)

    return {
        "week_start": start_str,
        "week_end": end_str,
        "meals_completed_count": meals_completed,
        "meals_total": meals_total,
        "completion_pct": completion_pct,
        "avg_weight": avg_weight,
        "avg_water": avg_water,
        "streak_days": streak,
        "notes": notes,
        "days": [serialize_day_summary(log) for log in logs],
    }


def serialize_day_summary(log):
    mc = log.get("meals_completed", {})
    completed_count = sum(1 for m in ["breakfast", "lunch", "snack", "dinner"] if mc.get(m, False))
    return {
        "date": log["date"],
        "meals_completed": completed_count,
        "meals_total": 4,
        "is_completed": log.get("is_completed", False),
        "weight": log.get("weight"),
        "water_glasses": log.get("water_glasses"),
        "note": log.get("note"),
    }


async def compute_streak(user_id: str) -> int:
    streak = 0
    current = date.today()

    while True:
        date_str = current.isoformat()
        log = await daily_logs_collection.find_one({
            "user_id": user_id,
            "date": date_str,
            "is_completed": True,
        })
        if not log:
            break
        streak += 1
        current -= timedelta(days=1)

    return streak


@router.get("/streak")
async def get_streak(user=Depends(get_current_user)):
    user_id = str(user["_id"])
    streak = await compute_streak(user_id)
    return {"streak": streak}
