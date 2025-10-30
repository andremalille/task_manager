from fastapi import APIRouter, Path, Query
from app.core.security import *
from app.api.deps import *
from app.schemas.task import TaskRequest
from app.schemas.user import *
from app.models.task import Task


router = APIRouter(
    prefix="/admin",
    tags=["admin"],
)


@router.get("/users", status_code=status.HTTP_200_OK)
async def get_users(user: user_dependency, db: db_dependency):
    """
    Retrieve all users in the system to an admin
    :param user:
    :param db:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    return db.query(User).all()


@router.get("/users/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency, user_id: int = Path(gt=0)):
    """
    Retrieve a specific user to an admin
    :param user:
    :param db:
    :param user_id:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    user_model = db.query(User).filter(User.id == user_id).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="User not found")

    return db.query(User).filter(User.id == user_id).first()


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user: user_dependency, db: db_dependency, user_id: int = Path(gt=0)):
    """
    Delete a specific user to an admin
    :param user:
    :param db:
    :param user_id:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    user_model = db.query(User).filter(User.id == user_id).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="User not found")

    db.query(User).filter(User.id == user_id).delete()
    db.commit()


@router.get("/tasks", status_code=status.HTTP_200_OK)
async def get_tasks(user: user_dependency, db: db_dependency):
    """
    Retrieve all tasks in the system to an admin
    :param user:
    :param db:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    return db.query(Task).all()


@router.get("/tasks/{task_id}", status_code=status.HTTP_200_OK)
async def get_task(user: user_dependency, db: db_dependency, task_id: int = Path(gt=0)):
    """
    Retrieve a specific task to an admin
    :param user:
    :param db:
    :param task_id:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.id == task_id).first()
    if task_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")

    return db.query(Task).filter(Task.id == task_id).first()


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(user: user_dependency, db: db_dependency, task_id: int = Path(gt=0)):
    """
    Delete a specific task to an admin
    :param user:
    :param db:
    :param task_id:
    :return:
    """
    if user is None or user.get('is_admin') is not True:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.id == task_id).first()
    if task_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")

    db.query(Task).filter(Task.id == task_id).delete()
    db.commit()
