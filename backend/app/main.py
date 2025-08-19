from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from .database import init_database
from .deps import get_current_user_optional
from .routers import auth, forum, itinerary, poi, weather


BASE_DIR = Path(__file__).resolve().parent


def create_app() -> FastAPI:
    app = FastAPI(title="KBR Travel Planner MVP", version="0.1.0")

    app.add_middleware(
        SessionMiddleware,
        secret_key="dev-secret-change-in-prod",
        same_site="lax",
        session_cookie="kbr_session",
    )

    static_dir = BASE_DIR / "static"
    templates_dir = BASE_DIR / "templates"
    static_dir.mkdir(parents=True, exist_ok=True)
    templates_dir.mkdir(parents=True, exist_ok=True)

    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
    templates = Jinja2Templates(directory=str(templates_dir))

    @app.on_event("startup")
    def on_startup() -> None:
        init_database()

    @app.get("/", response_class=HTMLResponse)
    def index(request: Request, user=Depends(get_current_user_optional)):
        return templates.TemplateResponse(
            "home.html",
            {
                "request": request,
                "user": user,
                "now": datetime.utcnow(),
            },
        )

    @app.get("/map", response_class=HTMLResponse)
    def map_page(request: Request, user=Depends(get_current_user_optional)):
        return templates.TemplateResponse(
            "map.html",
            {
                "request": request,
                "user": user,
            },
        )

    @app.get("/about", response_class=HTMLResponse)
    def about(request: Request, user=Depends(get_current_user_optional)):
        return templates.TemplateResponse(
            "about.html",
            {
                "request": request,
                "user": user,
            },
        )

    app.include_router(auth.router, prefix="")
    app.include_router(poi.router, prefix="/api")
    app.include_router(itinerary.router, prefix="")
    app.include_router(forum.router, prefix="")
    app.include_router(weather.router, prefix="/api")

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

