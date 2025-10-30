from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base


class User(Base):
    """
    Model class that represents users
    """
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
