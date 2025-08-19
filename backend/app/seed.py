from __future__ import annotations

from sqlmodel import Session, select

from .models import ForumPost, ForumThread, Itinerary, ItineraryStop, POI, User
from .security import hash_password


def seed_if_empty(session: Session) -> None:
    has_users = session.exec(select(User)).first() is not None
    if has_users:
        return

    admin = User(
        email="admin@example.com",
        hashed_password=hash_password("admin123"),
        display_name="Administrator",
        is_admin=True,
    )
    session.add(admin)
    session.commit()
    session.refresh(admin)

    poi_elbrus = POI(
        name="Гора Эльбрус",
        description="Высочайшая вершина России и Европы. Популярное место для треккинга и горнолыжного отдыха.",
        latitude=43.3499,
        longitude=42.4453,
        category="mountain",
        season="summer_winter",
    )
    poi_chegem = POI(
        name="Чегемские водопады",
        description="Каскад водопадов в живописном ущелье.",
        latitude=43.4494,
        longitude=43.1569,
        category="waterfall",
        season="summer",
    )
    session.add(poi_elbrus)
    session.add(poi_chegem)
    session.commit()
    session.refresh(poi_elbrus)
    session.refresh(poi_chegem)

    itin = Itinerary(
        title="Выходные в Кабардино-Балкарии",
        description="Двухдневный маршрут: Эльбрус и Чегемские водопады",
        duration_days=2,
        author_id=admin.id,
        is_published=True,
    )
    session.add(itin)
    session.commit()
    session.refresh(itin)

    session.add_all(
        [
            ItineraryStop(itinerary_id=itin.id, poi_id=poi_elbrus.id, day_index=1),
            ItineraryStop(itinerary_id=itin.id, poi_id=poi_chegem.id, day_index=2),
        ]
    )
    session.commit()

    thread = ForumThread(title="Добро пожаловать!", author_id=admin.id)
    session.add(thread)
    session.commit()
    session.refresh(thread)

    session.add(
        ForumPost(
            thread_id=thread.id,
            author_id=admin.id,
            content="Поделитесь вашими маршрутами и впечатлениями о Кабардино-Балкарии!",
        )
    )
    session.commit()

