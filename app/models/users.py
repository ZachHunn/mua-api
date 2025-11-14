import uuid

from sqlmodel import SQLModel, Field
from datetime import datetime


class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    first_name: str
    last_name: str
    email: str
    created_at: datetime
    updated_at: datetime

    role_id: int | None = Field(default=None, foreign_key="role.id")
