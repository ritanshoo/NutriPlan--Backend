from typing import Literal, Optional
from pydantic import BaseModel, Field


class PinSetup(BaseModel):
    pin: str = Field(..., min_length=4, max_length=4, pattern=r"^[0-9]{4}$")


class PinVerify(BaseModel):
    pin: str = Field(..., min_length=4, max_length=4, pattern=r"^[0-9]{4}$")


class PinChange(BaseModel):
    current_pin: str = Field(..., min_length=4, max_length=4, pattern=r"^[0-9]{4}$")
    new_pin: str = Field(..., min_length=4, max_length=4, pattern=r"^[0-9]{4}$")


class TokenResponse(BaseModel):
    token: str
    message: str


class ProfileSetup(BaseModel):
    name: str
    age: int = Field(..., ge=16, le=60)
    weight: float = Field(..., gt=0)
    mode: Literal["gym", "no_gym"]


class ProfileUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = Field(None, ge=16, le=60)
    weight: Optional[float] = Field(None, gt=0)
    mode: Optional[Literal["gym", "no_gym"]] = None
