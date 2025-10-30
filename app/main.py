from fastapi import FastAPI
from app.core.config import settings
from app.core.security import bcrypt_context
from app.db.base import Base
from app.db.session import engine, SessionLocal
from starlette import status
from app.api import auth, users, tasks, admin
from app.models.user import User

app = FastAPI()


Base.metadata.create_all(bind=engine)


@app.get('/health-check', status_code=status.HTTP_200_OK)
async def health_check():
    """
    A health check endpoint.
    :return:
    """
    return {'status': 'ok'}


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(admin.router)


@app.on_event("startup")
async def create_first_admin():
    """
    Creates first admin user with given credentials if they do not exist to have the access to the admin endpoins
    :return:
    """
    if settings.ENVIRONMENT not in ["development", "testing"]:
        return

    db = SessionLocal()
    try:
        admin = db.query(User).filter(
            User.email == settings.FIRST_ADMIN_EMAIL
        ).first()

        if admin is None:
            db.add(User(
                username=settings.FIRST_ADMIN_USERNAME,
                email=settings.FIRST_ADMIN_EMAIL,
                hashed_password=bcrypt_context.hash(settings.FIRST_ADMIN_PASSWORD),
                is_admin=True,
                is_active=True
            ))
            db.commit()
            print("First admin user created automatically!")
        else:
            print("Admin already exists. No new admin created.")
    finally:
        db.close()

