from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class TaskStatus(str, Enum):
    """
    Enum class to represent task status
    """
    pending = 'pending'
    in_progress = 'in_progress'
    done = 'done'


class TaskPriority(str, Enum):
    """
    Enum class to represent task priority
    """
    low = 'low'
    medium = 'medium'
    high = 'high'


class TaskRequest(BaseModel):
    """
    Represents task request
    """
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=256)
    status: TaskStatus = Field(TaskStatus.pending)
    priority: TaskPriority = Field(TaskPriority.low)
    deadline: datetime = Field(datetime.now())
