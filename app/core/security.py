from datetime import datetime, timedelta
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.models.user import User
from app.core.config import settings
from fastapi import Depends, HTTPException
from starlette import status


bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl='auth/token')


def hash_password(password: str):
    """
    Hashes password using bcrypt context
    :param password:
    :return:
    """
    return bcrypt_context.hash(password)


def verify_password(password: str, hashed_password: str):
    """
    Verifies hashed password using bcrypt context
    :param password:
    :param hashed_password:
    :return:
    """
    return bcrypt_context.verify(password, hashed_password)


def authenticate_user(username: str, password: str, db):
    """
    Authenticates user if the password matches hashed password
    :param username:
    :param password:
    :param db:
    :return:
    """
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


def create_access_token(username: str, user_id: int, is_admin: bool, expires_delta: timedelta = None):
    """
    Creates a JWT token for the user
    :param username:
    :param user_id:
    :param is_admin:
    :param expires_delta:
    :return:
    """
    to_encode = {'username': username, 'id': user_id, 'is_admin': is_admin}
    if expires_delta:
        expire = datetime.now() + expires_delta
    else:
        expire = datetime.now() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp': expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
    """
    Gets current user from JWT token
    :param token:
    :return:
    """
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get('username')
        user_id: str = payload.get('id')
        is_admin: bool = payload.get('is_admin')
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail='Could not validate credentials',)
        return {'username': username, 'id': user_id, 'is_admin': is_admin}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail='Could not validate credentials',)
