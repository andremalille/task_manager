from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum as SqlEnum
from app.db.base import Base
from enum import Enum


class StatusEnum(str, Enum):
    """
    Enum class to represent the status of the task.
    """
    pending = 'pending'
    in_progress = 'in_progress'
    done = 'done'


class PriorityEnum(str, Enum):
    """
    Enum class to represent the priority of the task.
    """
    low = 'low'
    medium = 'medium'
    high = 'high'


class Task(Base):
    """
    Model class to represent the tasks of the users.
    """
    __tablename__ = 'task'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    status = Column(SqlEnum(StatusEnum), default=StatusEnum.pending)
    priority = Column(SqlEnum(PriorityEnum), default=PriorityEnum.low)
    deadline = Column(DateTime)
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())
    user_id = Column(Integer, ForeignKey('user.id'))
