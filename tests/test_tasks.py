from app import models
from tests.utils import *
from app.api.tasks import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_get_tasks_authenticated(test_task):
    """
    Test get tasks for an authenticated user
    :param test_task:
    :return:
    """
    response = client.get('/task')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'title': 'test', 'description': 'test', 'status': 'pending',
                                'priority': 'low', 'deadline': '2021-01-01T00:00:00',
                                'created_at': '2020-01-01T00:00:00', 'updated_at': '2020-01-01T00:00:00',
                                'user_id': 1, 'id': 1}]


def test_get_task_authenticated(test_task):
    """
    Test get a specific for an authenticated user
    :param test_task:
    :return:
    """
    response = client.get('/task/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'title': 'test', 'description': 'test', 'status': 'pending',
                               'priority': 'low', 'deadline': '2021-01-01T00:00:00',
                               'created_at': '2020-01-01T00:00:00', 'updated_at': '2020-01-01T00:00:00',
                               'user_id': 1, 'id': 1}


def test_get_task_not_found_authenticated(test_task):
    """
    Test get a task that doesn't exist for an authenticated user'
    :param test_task:
    :return:
    """
    response = client.get('/task/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Task not found'}


def test_create_task(test_task):
    """
    Test creating a new task
    :param test_task:
    :return:
    """
    request_data = {
        'title': 'test2',
        'description': 'test2',
        'status': 'pending',
        'priority': 'low',
        'deadline': datetime(year=2021, month=1, day=1).isoformat(),
    }

    response = client.post('/task/create-task', json=request_data)
    assert response.status_code == status.HTTP_201_CREATED

    db = TestingSessionLocal()
    model = db.query(Task).filter(Task.id == 2).first()
    assert model.title == request_data.get('title')
    assert model.description == request_data.get('description')
    assert model.status == request_data.get('status')
    assert model.priority == request_data.get('priority')
    assert model.deadline.date() == datetime(year=2021, month=1, day=1).date()


def test_update_task(test_task):
    """
    Test updating a task
    :param test_task:
    :return:
    """
    request_data = {
        'title': 'test2',
        'description': 'test2',
        'status': 'done',
        'priority': 'low',
        'deadline': datetime(year=2021, month=1, day=1).isoformat(),
    }

    response = client.put('/task/update-task/1', json=request_data)
    assert response.status_code == status.HTTP_200_OK

    db = TestingSessionLocal()
    model = db.query(Task).filter(Task.id == 1).first()
    assert model.title == 'test2'
    assert model.description == 'test2'
    assert model.status == 'done'


def test_update_task_not_found(test_task):
    """
    Test updating a task that doesn't exist'
    :param test_task:
    :return:
    """
    request_data = {
        'title': 'test2',
        'description': 'test2',
        'status': 'done',
        'priority': 'low',
        'deadline': datetime(year=2021, month=1, day=1).isoformat(),
    }

    response = client.put('/task/update-task/999', json=request_data)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Task not found'}


def test_delete_task_authenticated(test_task):
    """
    Test deleting a task
    :param test_task:
    :return:
    """
    response = client.delete('/task/delete-task/1')
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Task).filter(Task.id == 1).first()
    assert model is None


def test_delete_task_not_found_authenticated(test_task):
    """
    Test deleting a task that doesn't exist'
    :param test_task:
    :return:
    """
    response = client.delete('/task/delete-task/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Task not found'}


def test_filter_found(test_task):
    """
    Test filtering tasks
    :param test_task:
    :return:
    """
    response = client.get('/task/filter?priority=low')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 1
    assert response.json()[0]['priority'] == 'low'

    db = TestingSessionLocal()
    new_task = Task(
        title='test2',
        description='test2',
        priority='medium',
        status='done',
        deadline=datetime(year=2022, month=1, day=1),
        user_id=1,
    )
    db.add(new_task)
    db.commit()

    response = client.get('/task/filter?sort_by=deadline&order=desc')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 2
    assert response.json()[0]['deadline'] > response.json()[1]['deadline']

    db.delete(new_task)
    db.commit()


def test_filter_not_found(test_task):
    """
    Test filtering tasks that don't exist'
    :param test_task:
    :return:
    """
    response = client.get('/task/filter?priority=high')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Tasks not found'}


def test_due_tomorrow_found(test_task):
    """
    Test filtering tasks that are due tomorrow
    :param test_task:
    :return:
    """
    db = TestingSessionLocal()
    new_task = Task(
        title='test2',
        description='test2',
        priority='medium',
        status='done',
        deadline=datetime.combine(datetime.now().date() + timedelta(days=1), datetime.min.time()),
        user_id=1,
    )
    db.add(new_task)
    db.commit()

    response = client.get('/task/due-tomorrow')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 1
    assert response.json()[0]['title'] == 'test2'

    db.delete(new_task)
    db.commit()


def test_due_tomorrow_not_found(test_task):
    """
    Test filtering tasks that are due tomorrow that don't exist'
    :param test_task:
    :return:
    """
    response = client.get('/task/due-tomorrow')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Tasks not found'}
