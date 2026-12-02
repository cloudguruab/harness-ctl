"""Health endpoint and client adapter tests."""

from __future__ import annotations

import pytest
from django.urls import reverse

from api.clients.auth import get_auth_client
from api.clients.auth.local import LocalAuthClient


@pytest.mark.django_db
def test_health_endpoint(client):
    response = client.get(reverse("health"))
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_local_auth_client():
    token = get_auth_client().call_api("refresh")
    assert token.access == "local-refresh"
    assert token.refresh == "local-refresh"
    assert isinstance(get_auth_client(), LocalAuthClient)
