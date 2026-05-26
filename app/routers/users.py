from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

from app.database import SessionLocal
from app import crud
from app.schemas import UserCreate

router = APIRouter(prefix="/users", tags=["Users"])


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

        @router.post("/")
        def create_user(user: UserCreate, db: Session = Depends(get_db)):
         return crud.create_user(db, user)


@router.get("/")
def read_users(db: Session = Depends(get_db)):
    return crud.get_users(db)