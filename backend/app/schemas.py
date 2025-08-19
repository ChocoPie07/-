from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class RegisterForm(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)
    display_name: str = Field(min_length=2)


class LoginForm(BaseModel):
    email: EmailStr
    password: str


class POICreate(BaseModel):
    name: str
    description: str = ""
    latitude: float
    longitude: float
    category: str = "sight"
    season: str = "any"
    photo_url: Optional[str] = None


class ItineraryCreate(BaseModel):
    title: str
    description: str = ""
    duration_days: int = 1
    stop_poi_ids: list[int] = []

