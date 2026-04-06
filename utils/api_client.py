from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


@dataclass
class APIClient:
    base_url: str
    timeout: int = 15

    def __post_init__(self) -> None:
        self.session = requests.Session()
        retries = Retry(
            total=3,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def ping(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/ping", timeout=self.timeout)

    def create_token(self, username: str, password: str) -> requests.Response:
        payload = {"username": username, "password": password}
        return self.session.post(f"{self.base_url}/auth", json=payload, timeout=self.timeout)

    def create_booking(self, payload: dict[str, Any]) -> requests.Response:
        return self.session.post(f"{self.base_url}/booking", json=payload, timeout=self.timeout)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def update_booking(self, booking_id: int, payload: dict[str, Any], token: str | None = None) -> requests.Response:
        headers = self._auth_headers(token)
        return self.session.put(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=headers,
            timeout=self.timeout,
        )

    def partial_update_booking(self, booking_id: int, payload: dict[str, Any], token: str | None = None) -> requests.Response:
        headers = self._auth_headers(token)
        return self.session.patch(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=headers,
            timeout=self.timeout,
        )

    def delete_booking(self, booking_id: int, token: str | None = None) -> requests.Response:
        headers = self._auth_headers(token)
        return self.session.delete(f"{self.base_url}/booking/{booking_id}", headers=headers, timeout=self.timeout)

    @staticmethod
    def _auth_headers(token: str | None) -> dict[str, str]:
        if not token:
            return {}
        return {"Cookie": f"token={token}"}
