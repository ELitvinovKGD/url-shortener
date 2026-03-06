from pydantic import BaseModel, HttpUrl


class LinkCreate(BaseModel):
    url: HttpUrl


class LinkStats(BaseModel):
    short_id: str
    url: HttpUrl
    clicks: int
