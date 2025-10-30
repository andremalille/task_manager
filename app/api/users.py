from fastapi import APIRouter
from app.core.security import *
from app.api.deps import *
from app.schemas.user import *


router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("/", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
    """
    Retrieves a user info for an authenticated user
    :param user:
    :param db:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")
    return db.query(User).filter(User.id == user.get('id')).first()


@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency, password_request: PasswordRequest):
    """
    Changes a password for an authenticated user
    :param user:
    :param db:
    :param password_request:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    user_model = db.query(User).filter(User.id == user.get('id')).first()
    if not verify_password(password_request.old_password, user_model.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect password")

    user_model.hashed_password = hash_password(password_request.new_password)
    db.add(user_model)
    db.commit()
