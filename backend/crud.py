from sqlalchemy.orm import Session
from .models import User, Post
from .schemas import UserCreate, PostCreate
from .auth import get_password_hash

def create_user(db: Session, user: UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = User(username=user.username, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def create_post(db: Session, post: PostCreate, author_id: int):
    db_post = Post(title=post.title, content=post.content, author_id=author_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_posts(db: Session, skip: int = 0, limit: int = 100):
    posts = db.query(Post).offset(skip).limit(limit).all()
    for post in posts:
        post.author = get_user_by_username(db, post.author.username) if post.author else None
    return posts