from __future__ import annotations

import pytest

from utils.test_data import booking_payload


@pytest.mark.boundary
def test_create_booking_with_long_firstname(client):
    long_name = "A" * 255
    response = client.create_booking(booking_payload(firstname=long_name))
    assert response.status_code == 200

    booking_id = response.json()["bookingid"]
    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200
    assert get_response.json()["firstname"] == long_name


@pytest.mark.boundary
def test_create_booking_with_zero_totalprice(client):
    response = client.create_booking(booking_payload(totalprice=0))
    assert response.status_code == 200
    assert response.json()["booking"]["totalprice"] == 0


@pytest.mark.boundary
@pytest.mark.xfail(reason="Known API behavior: invalid date range is accepted", strict=False)
def test_create_booking_checkout_before_checkin_should_be_rejected(client):
    response = client.create_booking(
        booking_payload(
            bookingdates={
                "checkin": "2026-04-10",
                "checkout": "2026-04-05",
            }
        )
    )
    assert response.status_code >= 400
