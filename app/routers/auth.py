from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from app.database import users_collection
from app.auth import hash_pin, verify_pin, create_token, get_current_user
from app.models.user import PinSetup, PinVerify, PinChange, TokenResponse

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/setup-pin", response_model=TokenResponse)
async def setup_pin(data: PinSetup):
    existing = await users_collection.find_one()
    if existing:
        raise HTTPException(status_code=409, detail="PIN already set up")

    now = datetime.now(timezone.utc)
    result = await users_collection.insert_one({
        "pin_hash": hash_pin(data.pin),
        "name": "",
        "age": 0,
        "weight": 0,
        "mode": "gym",
        "created_at": now,
        "updated_at": now,
    })

    token = create_token(str(result.inserted_id))
    return TokenResponse(token=token, message="PIN created successfully")


@router.post("/verify-pin", response_model=TokenResponse)
async def verify_pin_endpoint(data: PinVerify):
    user = await users_collection.find_one()
    if not user:
        raise HTTPException(status_code=404, detail="No user found. Set up PIN first.")

    if not verify_pin(data.pin, user["pin_hash"]):
        raise HTTPException(status_code=401, detail="Invalid PIN")

    token = create_token(str(user["_id"]))
    return TokenResponse(token=token, message="PIN verified successfully")


@router.get("/check")
async def check_user_exists():
    user = await users_collection.find_one()
    has_profile = bool(user and user.get("name"))
    return {
        "exists": user is not None,
        "has_profile": has_profile,
    }


@router.put("/change-pin")
async def change_pin(data: PinChange, user=Depends(get_current_user)):
    if not verify_pin(data.current_pin, user["pin_hash"]):
        raise HTTPException(status_code=401, detail="Current PIN is incorrect")

    await users_collection.update_one(
        {"_id": user["_id"]},
        {"$set": {
            "pin_hash": hash_pin(data.new_pin),
            "updated_at": datetime.now(timezone.utc),
        }},
    )
    return {"message": "PIN changed successfully"}
