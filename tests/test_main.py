from tests.utils import *
from fastapi import status


def test_return_health_check():
    """
    Test the healthcheck endpoint
    :return:
    """
    response = client.get("/health-check")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}
