import os
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, Request
from jose import JWTError, jwt
from passlib.hash import bcrypt
from app.database import users_collection

PIN_SECRET = os.getenv("PIN_SECRET", "default-secret-change-me")
ALGORITHM = "HS256"
TOKEN_EXPIRY_DAYS = 7


def hash_pin(pin: str) -> str:
    return bcrypt.hash(pin)


def verify_pin(pin: str, hashed: str) -> bool:
    return bcrypt.verify(pin, hashed)


def create_token(user_id: str) -> str:
    payload = {
        "user_id": user_id,
        "exp": datetime.now(timezone.utc) + timedelta(days=TOKEN_EXPIRY_DAYS),
    }
    return jwt.encode(payload, PIN_SECRET, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, PIN_SECRET, algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


async def get_current_user(request: Request):
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header[7:]
    else:
        raise HTTPException(status_code=401, detail="Missing authorization token")

    payload = decode_token(token)
    user = await users_collection.find_one({"_id": __import__("bson").ObjectId(payload["user_id"])})
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user
