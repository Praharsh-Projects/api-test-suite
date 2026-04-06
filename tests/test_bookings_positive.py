from __future__ import annotations

import pytest

from utils.test_data import booking_payload


@pytest.mark.regression
def test_create_booking_and_get_by_id(client):
    create_response = client.create_booking(booking_payload())
    assert create_response.status_code == 200

    body = create_response.json()
    booking_id = body["bookingid"]

    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200
    assert get_response.json()["firstname"] == "QA"


@pytest.mark.regression
def test_update_booking_with_valid_token(client, auth_token):
    create_response = client.create_booking(booking_payload(firstname="Initial"))
    booking_id = create_response.json()["bookingid"]

    updated_payload = booking_payload(firstname="Updated", additionalneeds="Late Checkout")
    update_response = client.update_booking(booking_id, updated_payload, token=auth_token)

    assert update_response.status_code == 200
    assert update_response.json()["firstname"] == "Updated"


@pytest.mark.regression
def test_delete_booking_with_valid_token(client, auth_token):
    create_response = client.create_booking(booking_payload())
    booking_id = create_response.json()["bookingid"]

    delete_response = client.delete_booking(booking_id, token=auth_token)
    assert delete_response.status_code == 201

    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 404


def test_partial_update_booking(client, auth_token):
    create_response = client.create_booking(booking_payload(additionalneeds="Breakfast"))
    booking_id = create_response.json()["bookingid"]

    patch_response = client.partial_update_booking(
        booking_id,
        payload={"additionalneeds": "Dinner"},
        token=auth_token,
    )

    assert patch_response.status_code == 200
    assert patch_response.json()["additionalneeds"] == "Dinner"
