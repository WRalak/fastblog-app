from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class User(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True

class PostCreate(BaseModel):
    title: str
    content: str

class Post(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    created_at: datetime
    author: Optional[User] = None  # Will be populated in response

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str