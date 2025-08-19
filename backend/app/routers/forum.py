from __future__ import annotations

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select

from ..database import get_session
from ..deps import get_current_user
from ..models import ForumPost, ForumThread


router = APIRouter(prefix="/forum", tags=["forum"])

templates = Jinja2Templates(directory="backend/app/templates")


@router.get("/", response_class=HTMLResponse)
def forum_index(request: Request, session: Session = Depends(get_session)):
    threads = session.exec(select(ForumThread)).all()
    return templates.TemplateResponse(
        "forum_index.html", {"request": request, "threads": threads}
    )


@router.post("/threads")
def create_thread(
    request: Request,
    title: str = Form(...),
    user=Depends(get_current_user),
    session: Session = Depends(get_session),
):
    thread = ForumThread(title=title, author_id=user.id)
    session.add(thread)
    session.commit()
    session.refresh(thread)
    return RedirectResponse(url=f"/forum/threads/{thread.id}", status_code=302)


@router.get("/threads/{thread_id}", response_class=HTMLResponse)
def thread_detail(thread_id: int, request: Request, session: Session = Depends(get_session)):
    thread = session.get(ForumThread, thread_id)
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    posts = session.exec(
        select(ForumPost).where(ForumPost.thread_id == thread_id)
    ).all()
    return templates.TemplateResponse(
        "forum_thread.html", {"request": request, "thread": thread, "posts": posts}
    )


@router.post("/threads/{thread_id}/posts")
def create_post(
    request: Request,
    thread_id: int,
    content: str = Form(...),
    user=Depends(get_current_user),
    session: Session = Depends(get_session),
):
    thread = session.get(ForumThread, thread_id)
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    post = ForumPost(thread_id=thread_id, author_id=user.id, content=content)
    session.add(post)
    session.commit()
    return RedirectResponse(url=f"/forum/threads/{thread_id}", status_code=302)

