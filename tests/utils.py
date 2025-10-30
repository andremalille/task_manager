from datetime import datetime
from sqlalchemy import create_engine, StaticPool, text
from sqlalchemy.orm import sessionmaker
from app.db.base import Base
from fastapi.testclient import TestClient
import pytest
from app.models.task import Task
from app.models.user import User
from app.core.security import bcrypt_context
from app.main import app
import os


"""
Connect to a test database
"""
SQLALCHEMY_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql://user:password@db:5432/task_manager_test_db"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL, poolclass=StaticPool)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    """
    Override database to use the test session for testing
    :return:
    """
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    """
    Mock an authenticated user
    :return:
    """
    return {'username': 'test', 'id': 1, 'is_admin': True}


client = TestClient(app)


@pytest.fixture(scope="function", autouse=True)
def clean_database():
    """
    Fixture to clean the test database before and after the tests
    :return:
    """
    with engine.connect() as connection:
        connection.execute(text('DELETE FROM "task";'))
        connection.execute(text('DELETE FROM "user";'))
        connection.execute(text('ALTER SEQUENCE task_id_seq RESTART WITH 1;'))
        connection.execute(text('ALTER SEQUENCE user_id_seq RESTART WITH 1;'))
        connection.commit()
    yield
    with engine.connect() as connection:
        connection.execute(text('DELETE FROM "task";'))
        connection.execute(text('DELETE FROM "user";'))
        connection.commit()


@pytest.fixture
def test_user():
    """
    Fixture to create a test user
    :return:
    """
    user = User(
        username='test',
        email='test@gmail.com',
        hashed_password=bcrypt_context.hash('test'),
        is_admin=True,
    )

    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    db.refresh(user)
    yield user
    db.close()


@pytest.fixture
def test_task(test_user):
    """
    Fixture to create a test task
    :param test_user:
    :return:
    """
    task = Task(
        title='test',
        description='test',
        status='pending',
        priority='low',
        deadline=datetime(year=2021, month=1, day=1),
        created_at=datetime(year=2020, month=1, day=1),
        updated_at=datetime(year=2020, month=1, day=1),
        user_id=test_user.id,
    )

    db = TestingSessionLocal()
    db.add(task)
    db.commit()
    db.refresh(task)
    yield task
    db.close()
