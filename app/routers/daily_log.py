from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query
from app.auth import get_current_user
from app.database import daily_logs_collection
from app.models.daily_log import DailyLogCreate

router = APIRouter(prefix="/api/daily-log", tags=["daily-log"])


def serialize_log(log):
    return {
        "id": str(log["_id"]),
        "user_id": log["user_id"],
        "date": log["date"],
        "meals_completed": log.get("meals_completed", {}),
        "weight": log.get("weight"),
        "water_glasses": log.get("water_glasses"),
        "note": log.get("note"),
        "is_completed": log.get("is_completed", False),
        "created_at": log.get("created_at", ""),
    }


@router.post("")
async def save_daily_log(data: DailyLogCreate, user=Depends(get_current_user)):
    user_id = str(user["_id"])
    now = datetime.now(timezone.utc)

    doc = {
        "user_id": user_id,
        "date": data.date,
        "meals_completed": data.meals_completed.model_dump(),
        "weight": data.weight,
        "water_glasses": data.water_glasses,
        "note": data.note,
        "is_completed": data.is_completed,
        "updated_at": now,
    }

    result = await daily_logs_collection.update_one(
        {"user_id": user_id, "date": data.date},
        {"$set": doc, "$setOnInsert": {"created_at": now}},
        upsert=True,
    )

    if result.upserted_id:
        log = await daily_logs_collection.find_one({"_id": result.upserted_id})
    else:
        log = await daily_logs_collection.find_one({"user_id": user_id, "date": data.date})

    return serialize_log(log)


@router.get("/range")
async def get_daily_logs_range(
    start: str = Query(..., pattern=r"^\d{4}-\d{2}-\d{2}$"),
    end: str = Query(..., pattern=r"^\d{4}-\d{2}-\d{2}$"),
    user=Depends(get_current_user),
):
    user_id = str(user["_id"])
    cursor = daily_logs_collection.find({
        "user_id": user_id,
        "date": {"$gte": start, "$lte": end},
    })
    logs = await cursor.to_list(length=31)
    return [serialize_log(log) for log in logs]


@router.get("/{date}")
async def get_daily_log(date: str, user=Depends(get_current_user)):
    user_id = str(user["_id"])
    log = await daily_logs_collection.find_one({"user_id": user_id, "date": date})

    if not log:
        return {
            "id": None,
            "user_id": user_id,
            "date": date,
            "meals_completed": {"breakfast": False, "lunch": False, "snack": False, "dinner": False},
            "weight": None,
            "water_glasses": None,
            "note": None,
            "is_completed": False,
            "created_at": None,
        }

    return serialize_log(log)
