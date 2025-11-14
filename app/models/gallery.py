import uuid

from sqlmodel import SQLModel, Field
from datetime import datetime


class Gallery(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid, primary_key=True)
    title: str
    media_type: str
    alt_text: str
    description: str | None = None
    tags: list[str]
    uploud_date: datetime
