from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    display_name: str
    is_admin: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships omitted in MVP to simplify SQLAlchemy typing on Python 3.13


class POI(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str = Field(default="")
    latitude: float
    longitude: float
    category: str = Field(default="sight")
    season: str = Field(default="any")
    photo_url: Optional[str] = None

    # Relationship omitted in MVP


class Itinerary(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str = Field(default="")
    duration_days: int = Field(default=1)
    is_published: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    author_id: int = Field(foreign_key="user.id")
    # Relationship omitted in MVP

    # Relationship omitted in MVP


class ItineraryStop(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    itinerary_id: int = Field(foreign_key="itinerary.id")
    poi_id: int = Field(foreign_key="poi.id")
    day_index: int = Field(default=1, index=True)
    notes: str = Field(default="")

    # Relationship omitted in MVP


class ForumThread(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    author_id: int = Field(foreign_key="user.id")
    # Relationship omitted in MVP

    # Relationship omitted in MVP


class ForumPost(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    thread_id: int = Field(foreign_key="forumthread.id")
    author_id: int = Field(foreign_key="user.id")

    # Relationship omitted in MVP

