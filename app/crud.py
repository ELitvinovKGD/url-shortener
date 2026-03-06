import random
import string

from sqlalchemy.orm import Session
from app.models import Link


# функция генерация короткого id (короткой ссылки)
def generate_short_id(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(length))


# создание новой записи в бд
def create_link(db: Session, original_url: str) -> Link:
    while True:
        short_id = generate_short_id()

        found_short_id = get_link_by_short_id(db, short_id)

        if found_short_id is None:
            break

    link = Link(original_url=original_url, short_id=short_id, clicks=0)

    db.add(link)
    db.commit()
    db.refresh(link)

    return link


# возврат полной ссылки по короткому id
def get_link_by_short_id(db: Session, short_id: str) -> Link:
    return db.query(Link).filter(Link.short_id == short_id).first()


# добовление клика при возврате полной ссылки
def increment_clicks(db: Session, link: Link):
    link.clicks += 1
    db.commit()
