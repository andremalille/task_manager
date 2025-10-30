from tests.utils import *
from app.api.auth import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_get_user(test_user):
    """
    Test getting a user info for an authenticated user
    :param test_user:
    :return:
    """
    response = client.get('/users')
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] == 'test'
    assert response.json()['email'] == 'test@gmail.com'
    assert response.json()['is_admin'] is True


def test_change_password(test_user):
    """
    Test changing a password for an authenticated user with correct credentials
    :param test_user:
    :return:
    """
    response = client.put('/users/password', json={'old_password': 'test', 'new_password': 'password'})
    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_change_password_incorrect_password(test_user):
    """
    Test changing a password for an authenticated user with incorrect credentials
    :param test_user:
    :return:
    """
    response = client.put('/users/password', json={'old_password': 'fail', 'new_password': 'password'})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail': 'Incorrect password'}
