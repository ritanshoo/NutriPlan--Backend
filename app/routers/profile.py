from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from app.auth import get_current_user
from app.database import users_collection, daily_logs_collection
from app.models.user import ProfileSetup, ProfileUpdate

router = APIRouter(prefix="/api/profile", tags=["profile"])


@router.get("")
async def get_profile(user=Depends(get_current_user)):
    return {
        "name": user.get("name", ""),
        "age": user.get("age", 0),
        "weight": user.get("weight", 0),
        "mode": user.get("mode", "gym"),
    }


@router.post("/setup")
async def setup_profile(data: ProfileSetup, user=Depends(get_current_user)):
    await users_collection.update_one(
        {"_id": user["_id"]},
        {"$set": {
            "name": data.name,
            "age": data.age,
            "weight": data.weight,
            "mode": data.mode,
            "updated_at": datetime.now(timezone.utc),
        }},
    )
    return {"message": "Profile set up successfully"}


@router.put("/update")
async def update_profile(data: ProfileUpdate, user=Depends(get_current_user)):
    updates = {k: v for k, v in data.model_dump().items() if v is not None}
    if not updates:
        return {"message": "No changes"}

    updates["updated_at"] = datetime.now(timezone.utc)
    await users_collection.update_one({"_id": user["_id"]}, {"$set": updates})
    return {"message": "Profile updated successfully"}


@router.post("/reset-data")
async def reset_data(user=Depends(get_current_user)):
    result = await daily_logs_collection.delete_many({"user_id": str(user["_id"])})
    return {"message": f"Deleted {result.deleted_count} daily logs"}
