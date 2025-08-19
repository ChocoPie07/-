from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from ..database import get_session
from ..models import POI
from ..schemas import POICreate


router = APIRouter(prefix="/poi", tags=["poi"])


@router.get("/")
def list_poi(session: Session = Depends(get_session)) -> list[POI]:
    return session.exec(select(POI)).all()


@router.post("/", status_code=201)
def create_poi(payload: POICreate, session: Session = Depends(get_session)) -> POI:
    poi = POI(**payload.dict())
    session.add(poi)
    session.commit()
    session.refresh(poi)
    return poi


@router.get("/{poi_id}")
def get_poi(poi_id: int, session: Session = Depends(get_session)) -> POI:
    poi = session.get(POI, poi_id)
    if not poi:
        raise HTTPException(status_code=404, detail="POI not found")
    return poi

