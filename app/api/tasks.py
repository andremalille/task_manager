from fastapi import APIRouter, Path, Query
from app.core.security import *
from app.api.deps import *
from app.schemas.task import TaskRequest
from app.schemas.user import *
from app.models.task import Task

router = APIRouter(
    prefix="/task",
    tags=["task"],
)


@router.get("/", status_code=status.HTTP_200_OK)
async def read_tasks(user: user_dependency, db: db_dependency):
    """
    Retrieve all tasks for an authenticated user
    :param user:
    :param db:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")
    return db.query(Task).filter(Task.user_id == user.get('id')).all()


@router.post("/create-task", status_code=status.HTTP_201_CREATED)
async def create_task(user: user_dependency, db: db_dependency, task_request: TaskRequest):
    """
    Create a new task for an authenticated user
    :param user:
    :param db:
    :param task_request:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = Task(**task_request.model_dump(), user_id=user.get('id'))
    db.add(task_model)
    db.commit()


@router.put("/update-task/{task_id}", status_code=status.HTTP_200_OK)
async def update_task(user: user_dependency, db: db_dependency, task_request: TaskRequest, task_id: int = Path(gt=0)):
    """
    Update a task for an authenticated user
    :param user:
    :param db:
    :param task_request:
    :param task_id:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.id == task_id).filter(Task.user_id == user.get('id')).first()
    if task_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")

    task_model.title = task_request.title
    task_model.description = task_request.description
    task_model.status = task_request.status
    task_model.priority = task_request.priority
    task_model.deadline = task_request.deadline
    db.add(task_model)
    db.commit()


@router.delete("/delete-task/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(user: user_dependency, db: db_dependency, task_id: int = Path(gt=0)):
    """
    Delete a task for an authenticated user
    :param user:
    :param db:
    :param task_id:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.id == task_id).filter(Task.user_id == user.get('id')).first()
    if task_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")

    db.query(Task).filter(Task.id == task_id).filter(Task.user_id == user.get('id')).delete()
    db.commit()


@router.get("/filter", status_code=status.HTTP_200_OK)
async def filter_tasks(user: user_dependency, db: db_dependency, deadline_before: datetime | None = None,
                       priority: str | None = None, status_task: str | None = None, title: str | None = None,
                       sort_by: str | None = None, order: str | None = "asc"):
    """
    Filter all tasks for an authenticated user by priority, status, deadline and title
    :param user:
    :param db:
    :param deadline_before:
    :param priority:
    :param status_task:
    :param title:
    :param sort_by:
    :param order:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.user_id == user.get('id'))

    if deadline_before is not None:
        task_model = task_model.filter(Task.deadline <= deadline_before)
    if priority is not None:
        task_model = task_model.filter(Task.priority == priority)
    if status_task is not None:
        task_model = task_model.filter(Task.status == status_task)
    if title is not None:
        task_model = task_model.filter(Task.title.ilike(f"%{title}%"))

    if not task_model.all():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Tasks not found")

    sort_options = {
        'deadline': Task.deadline,
        'priority': Task.priority,
        'title': Task.title,
        'status': Task.status,
    }
    if sort_by is not None:
        if sort_by in sort_options:
            column = sort_options[sort_by]
            task_model = task_model.order_by(column.desc() if order == "desc" else column.asc())

    task_model = task_model.all()

    return task_model


@router.get("/due-tomorrow", status_code=status.HTTP_200_OK)
async def get_tasks_due_tomorrow(user: user_dependency, db: db_dependency):
    """
    Get all tasks with a deadline due tomorrow for an authenticated user
    :param user:
    :param db:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = (db.query(Task).filter(Task.user_id == user.get('id'))
                  .filter(Task.deadline >= datetime.now())
                  .filter(Task.deadline <= datetime.combine(datetime.now().date() + timedelta(days=1),
                                                            datetime.max.time()))).all()
    if not task_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Tasks not found")

    return task_model


@router.get('/{task_id}', status_code=status.HTTP_200_OK)
async def read_task(user: user_dependency, db: db_dependency, task_id: int = Path(gt=0)):
    """
    Retrieve a specific task for an authenticated user
    :param user:
    :param db:
    :param task_id:
    :return:
    """
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Not authenticated")

    task_model = db.query(Task).filter(Task.id == task_id).filter(Task.user_id == user.get('id')).first()
    if task_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")
    return task_model
