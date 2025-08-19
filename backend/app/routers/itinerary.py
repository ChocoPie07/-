from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select

from ..database import get_session
from ..deps import get_current_user
from ..models import Itinerary, ItineraryStop, POI
from ..schemas import ItineraryCreate


router = APIRouter(tags=["itinerary"])

templates = Jinja2Templates(directory="backend/app/templates")


@router.get("/itineraries", response_class=HTMLResponse)
def itineraries_page(request: Request, session: Session = Depends(get_session)):
    items = session.exec(select(Itinerary)).all()
    return templates.TemplateResponse(
        "itineraries.html", {"request": request, "itineraries": items}
    )


@router.get("/itineraries/new", response_class=HTMLResponse)
def new_itinerary_page(request: Request, session: Session = Depends(get_session)):
    pois = session.exec(select(POI)).all()
    return templates.TemplateResponse(
        "itinerary_new.html", {"request": request, "pois": pois}
    )


@router.post("/itineraries")
def create_itinerary(
    request: Request,
    payload: ItineraryCreate,
    user=Depends(get_current_user),
    session: Session = Depends(get_session),
):
    itin = Itinerary(
        title=payload.title,
        description=payload.description,
        duration_days=payload.duration_days,
        author_id=user.id,
    )
    session.add(itin)
    session.commit()
    session.refresh(itin)

    day_index = 1
    for poi_id in payload.stop_poi_ids:
        session.add(
            ItineraryStop(itinerary_id=itin.id, poi_id=poi_id, day_index=day_index)
        )
        day_index += 1
    session.commit()
    return RedirectResponse(url=f"/itineraries/{itin.id}", status_code=302)


@router.get("/itineraries/{itinerary_id}", response_class=HTMLResponse)
def itinerary_detail(itinerary_id: int, request: Request, session: Session = Depends(get_session)):
    itin = session.get(Itinerary, itinerary_id)
    if not itin:
        raise HTTPException(status_code=404, detail="Itinerary not found")
    stops = session.exec(
        select(ItineraryStop).where(ItineraryStop.itinerary_id == itinerary_id).order_by(ItineraryStop.day_index)
    ).all()
    return templates.TemplateResponse(
        "itinerary_detail.html", {"request": request, "itinerary": itin, "stops": stops}
    )

