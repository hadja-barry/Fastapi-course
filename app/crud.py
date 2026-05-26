import json

from sqlalchemy.orm import Session

from app.models import User
from app.schemas import UserCreate
from app.redis_client import redis_client


def create_user(db: Session, user: UserCreate):
    db_user = User(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    redis_client.delete("users")

    return db_user


def get_users(db: Session):
    cached_users = redis_client.get("users")

    if cached_users:
        return json.loads(cached_users)

    users = db.query(User).all()

    users_data = [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ]

    redis_client.set("users", json.dumps(users_data))

    return users_data