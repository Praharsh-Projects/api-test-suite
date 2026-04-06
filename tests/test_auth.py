from __future__ import annotations

import pytest


@pytest.mark.smoke
def test_ping_endpoint_returns_201(client):
    response = client.ping()
    assert response.status_code == 201


def test_auth_token_success(client):
    response = client.create_token(username="admin", password="password123")
    assert response.status_code == 200
    assert "token" in response.json()


@pytest.mark.negative
def test_auth_invalid_credentials(client):
    response = client.create_token(username="admin", password="bad-password")
    assert response.status_code == 200
    assert response.json().get("reason") == "Bad credentials"
