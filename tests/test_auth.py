from tests.utils import *
from app.api.auth import *
from jose import jwt
from datetime import timedelta


app.dependency_overrides[get_db] = override_get_db


def test_register(test_user):
    """
    Test registering a new user
    :param test_user:
    :return:
    """
    db = TestingSessionLocal()

    authenticated_user = authenticate_user(test_user.username, 'test', db)
    assert authenticated_user is not None
    assert authenticated_user.username == test_user.username

    non_existent_user = authenticate_user('fail', 'test', db)
    assert non_existent_user is False

    wrong_password_user = authenticate_user(test_user.username, 'fail', db)
    assert wrong_password_user is False


def test_create_access_token():
    """
    Test creating an access token
    :return:
    """
    username = 'test'
    user_id = 1
    is_admin = False
    expires_delta = timedelta(days=1)

    token = create_access_token(username, user_id, is_admin, expires_delta)

    decoded_token = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.ALGORITHM],
                               options={'verify_signature': False})

    assert decoded_token['username'] == username
    assert decoded_token['id'] == user_id
    assert decoded_token['is_admin'] == is_admin


@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    """
    Test getting the current user with valid token'
    :return:
    """
    encode = {'username': 'test', 'id': 1, 'is_admin': False}
    token = jwt.encode(encode, settings.JWT_SECRET_KEY, algorithm=settings.ALGORITHM)

    user = await get_current_user(token=token)
    assert user == {'username': 'test', 'id': 1, 'is_admin': False}


@pytest.mark.asyncio
async def test_get_current_user_invalid_token():
    """
    Test getting the current user with invalid token'
    :return:
    """
    encode = {'username': 'test'}
    token = jwt.encode(encode, settings.JWT_SECRET_KEY, algorithm=settings.ALGORITHM)

    with pytest.raises(HTTPException) as excinfo:
        await get_current_user(token=token)

    assert excinfo.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert excinfo.value.detail == 'Could not validate credentials'
