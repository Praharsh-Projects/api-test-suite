from __future__ import annotations

import pytest
import requests

from utils.test_data import booking_payload


@pytest.mark.negative
@pytest.mark.regression
def test_update_booking_without_token_is_forbidden(client, created_booking_id):
    response = client.update_booking(created_booking_id, booking_payload(firstname="NoAuth"), token=None)
    assert response.status_code == 403


@pytest.mark.negative
@pytest.mark.regression
def test_delete_booking_with_invalid_token_is_forbidden(client, created_booking_id):
    response = client.delete_booking(created_booking_id, token="invalid-token")
    assert response.status_code == 403


@pytest.mark.negative
def test_get_non_existent_booking_returns_404(client):
    response = client.get_booking(999_999_999)
    assert response.status_code == 404


@pytest.mark.negative
def test_create_booking_missing_required_field_returns_client_or_server_error(client):
    payload = booking_payload()
    payload.pop("lastname")

    response = client.create_booking(payload)
    assert response.status_code >= 400


@pytest.mark.negative
def test_create_booking_with_malformed_json_returns_400(base_url):
    response = requests.post(
        f"{base_url}/booking",
        data='{"firstname":"QA",',
        headers={"Content-Type": "application/json"},
        timeout=15,
    )
    assert response.status_code == 400
