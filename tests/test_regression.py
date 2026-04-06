from __future__ import annotations

import pytest

from utils.test_data import booking_payload


@pytest.mark.regression
def test_regression_auth_create_delete_flow(client, auth_token):
    create_response = client.create_booking(booking_payload(firstname="Regression"))
    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200

    delete_response = client.delete_booking(booking_id, token=auth_token)
    assert delete_response.status_code == 201


@pytest.mark.regression
def test_regression_unauthorized_update_stays_blocked(client, created_booking_id):
    response = client.partial_update_booking(
        created_booking_id,
        payload={"firstname": "Unauthorized"},
        token=None,
    )
    assert response.status_code == 403
