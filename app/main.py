from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.db import Base, SessionLocal, engine
from app.crud import create_link, get_link_by_short_id, increment_clicks
from app.models import Link
from app.schemas import LinkCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Shortener")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# эндпоинт статуса
@app.get("/health")
def health():
    return {"status": "ok"}

# эндпоинт создания короткой ссылки
@app.post("/shorten")
def shorten_link(payload: LinkCreate, db: Session = Depends(get_db)):
    link = create_link(db, str(payload.url))
    return {
        "short_id": link.short_id,
        "original_url": link.original_url,
        "clicks": link.clicks,
    }

# эндпоинт получения статистики по короткой ссылке
@app.get("/stats/{short_id}")
def get_link_stats(short_id: str, db: Session = Depends(get_db)):
    link = get_link_by_short_id(db, short_id)

    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")

    return {"short_id": link.short_id,
            "clicks": link.clicks,}

# эндпоинт редиректа по короткой ссылке + добавление статистики кликов
@app.get("/{short_id}")
def redirect_to_url(short_id: str, db: Session = Depends(get_db)):
    link = get_link_by_short_id(db, str(short_id))

    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")

    increment_clicks(db, link)
    return RedirectResponse(url=link.original_url, status_code=302)
