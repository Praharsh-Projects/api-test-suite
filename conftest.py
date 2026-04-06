from __future__ import annotations

import os

import pytest
import requests

from utils.api_client import APIClient
from utils.test_data import booking_payload


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BOOKER_BASE_URL", "https://restful-booker.herokuapp.com")


@pytest.fixture(scope="session")
def client(base_url: str) -> APIClient:
    return APIClient(base_url=base_url)


@pytest.fixture(scope="session", autouse=True)
def ensure_api_available(client: APIClient) -> None:
    try:
        response = client.ping()
    except requests.RequestException as exc:
        pytest.skip(f"Restful-Booker is unreachable: {exc}")
    if response.status_code != 201:
        pytest.skip(f"Restful-Booker ping returned unexpected status: {response.status_code}")


@pytest.fixture(scope="session")
def auth_token(client: APIClient) -> str:
    username = os.getenv("BOOKER_USERNAME", "admin")
    password = os.getenv("BOOKER_PASSWORD", "password123")
    response = client.create_token(username=username, password=password)
    assert response.status_code == 200, f"Auth request failed with status {response.status_code}"
    body = response.json()
    assert "token" in body, f"Token missing in response: {body}"
    return body["token"]


@pytest.fixture
def created_booking_id(client: APIClient) -> int:
    response = client.create_booking(booking_payload())
    assert response.status_code == 200, f"Booking creation failed with {response.status_code}"
    body = response.json()
    booking_id = body["bookingid"]
    yield booking_id
