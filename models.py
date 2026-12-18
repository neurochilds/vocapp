from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship, create_engine
from datetime import datetime

import os


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True) # creates an index for the username field for faster lookup time
    password_hash: str
    wants_updates: bool

    words: List['Word'] = Relationship(back_populates='user')

class Word(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    word: str = Field(index=True) 
    definition: str
    box_number: int
    last_reviewed_date: datetime
    next_review_date: datetime

    user_id: int = Field(default=None, foreign_key="user.id")
    user: Optional[User] = Relationship(back_populates='words')


_db_url = os.getenv("DATABASE_URL", "")
# SQLAlchemy needs postgresql://; some hosts (Neon, Heroku-style) hand out postgres://.
if _db_url.startswith("postgres://"):
    _db_url = "postgresql://" + _db_url[len("postgres://"):]
engine = create_engine(_db_url, pool_pre_ping=True)