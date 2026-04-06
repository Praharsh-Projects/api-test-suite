from __future__ import annotations

from copy import deepcopy


BASE_BOOKING = {
    "firstname": "QA",
    "lastname": "Engineer",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2026-04-10",
        "checkout": "2026-04-15",
    },
    "additionalneeds": "Breakfast",
}


def booking_payload(**overrides):
    payload = deepcopy(BASE_BOOKING)
    payload.update(overrides)
    return payload
