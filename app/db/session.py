from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.core.config import settings


"""
Engine that manages the connection pool
"""
engine = create_engine(settings.DATABASE_URL)


"""
Local session factory that will be used ro create SessionLocal objects
"""
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
