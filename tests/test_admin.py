from app import models
from tests.utils import *
from app.api.auth import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_get_users(test_user):
    """
    Test getting all users in the system to an admin
    :param test_user:
    :return:
    """
    response = client.get('/admin/users')
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)

    data = response.json()[0]

    assert data['id'] == 1
    assert data['username'] == 'test'
    assert data['email'] == 'test@gmail.com'
    assert data['is_admin'] is True
    assert data['is_active'] is True
    assert verify_password('test', data['hashed_password'])


def test_get_user(test_user):
    """
    Test getting a specific user to an admin
    :param test_user:
    :return:
    """
    response = client.get('/admin/users/1')
    assert response.status_code == status.HTTP_200_OK

    data = response.json()

    assert data['id'] == 1
    assert data['username'] == 'test'
    assert data['email'] == 'test@gmail.com'
    assert data['is_admin'] is True
    assert data['is_active'] is True
    assert verify_password('test', data['hashed_password'])


def test_get_user_not_found(test_user):
    """
    Test getting a specific user that doesn't exist to an admin
    :param test_user:
    :return:
    """
    response = client.get('/admin/users/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_delete_user(test_user):
    """
    Test deleting a specific user
    :param test_user:
    :return:
    """
    response = client.delete('/admin/users/1')
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(User).filter(User.id == 1).first()
    assert model is None


def test_delete_user_not_found(test_user):
    """
    Test deleting a specific user that doesn't exist to an admin'
    :param test_user:
    :return:
    """
    response = client.delete('/admin/users/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_get_tasks(test_task):
    """
    Test getting all tasks in the system to an admin
    :param test_task:
    :return:
    """
    response = client.get('/admin/tasks')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'title': 'test', 'description': 'test', 'status': 'pending',
                                'priority': 'low', 'deadline': '2021-01-01T00:00:00',
                                'created_at': '2020-01-01T00:00:00', 'updated_at': '2020-01-01T00:00:00',
                                'user_id': 1, 'id': 1}]


def test_get_task(test_task):
    """
    Test getting a specific task to an admin
    :param test_task:
    :return:
    """
    response = client.get('/admin/tasks/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'title': 'test', 'description': 'test', 'status': 'pending',
                               'priority': 'low', 'deadline': '2021-01-01T00:00:00',
                               'created_at': '2020-01-01T00:00:00', 'updated_at': '2020-01-01T00:00:00',
                               'user_id': 1, 'id': 1}


def test_get_task_not_found(test_task):
    """
    Test getting a specific task that doesn't exist to an admin'
    :param test_task:
    :return:
    """
    response = client.get('/admin/tasks/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Task not found'}


def test_delete_task(test_task):
    """
    Test deleting a specific task
    :param test_task:
    :return:
    """
    response = client.delete('/admin/tasks/1')
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Task).filter(Task.id == 1).first()
    assert model is None


def test_delete_task_not_found(test_task):
    """
    Test deleting a specific task that doesn't exist to an admin'
    :param test_task:
    :return:
    """
    response = client.delete('/admin/tasks/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Task not found'}
