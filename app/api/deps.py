from typing import Annotated
from app.db.session import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends
from app.core.security import get_current_user


def get_db():
    """
    Get database session
    :return:
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
