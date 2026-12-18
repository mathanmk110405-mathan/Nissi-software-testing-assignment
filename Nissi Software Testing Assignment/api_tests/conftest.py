
import os
import pytest
import requests

BASE_URL = "https://practice.expandtesting.com/notes/api"


@pytest.fixture(scope="session")
def api_session():
    """Create a reusable HTTP session."""
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json"
    })
    yield session
    session.close()


@pytest.fixture(scope="session")
def user_credentials():
    """Read test credentials from environment variables."""
    email = os.getenv("NOTES_API_EMAIL")
    password = os.getenv("NOTES_API_PASSWORD")

    if not email or not password:
        pytest.fail(
            "Set NOTES_API_EMAIL and NOTES_API_PASSWORD "
            "environment variables before running tests."
        )

    return {
        "email": email,
        "password": password
    }


@pytest.fixture(scope="session")
def auth_token(api_session, user_credentials):
    """Login and extract the authentication token."""

    response = api_session.post(
        f"{BASE_URL}/users/login",
        data=user_credentials,
        timeout=30
    )

    assert response.status_code == 200, (
        f"Login failed: HTTP {response.status_code}"
    )

    response_data = response.json()

    assert response_data.get("success") is True
    token = response_data["data"]["token"]

    assert token, "Authentication token is missing."

    return token


@pytest.fixture
def auth_headers(auth_token):
    """Return authentication headers."""
    return {
        "x-auth-token": auth_token,
        "Accept": "application/json"
    }


@pytest.fixture
def created_note(api_session, auth_headers):
    """Create a fresh note for each test that needs one."""

    note_data = {
        "title": "Python API Automation Test",
        "description": "Testing Notes API using Requests and Pytest",
        "category": "Work"
    }

    response = api_session.post(
        f"{BASE_URL}/notes",
        headers=auth_headers,
        data=note_data,
        timeout=30
    )

    assert response.status_code == 200, (
        f"Note creation failed: HTTP {response.status_code}"
    )

    body = response.json()

    assert body.get("success") is True
    assert body.get("data", {}).get("id")

    return body["data"]


@pytest.fixture
def deleted_note(api_session, auth_headers):
    """Create and delete a note for deletion verification."""

    note_data = {
        "title": "Delete Verification Test",
        "description": "Temporary note for delete testing",
        "category": "Work"
    }

    create_response = api_session.post(
        f"{BASE_URL}/notes",
        headers=auth_headers,
        data=note_data,
        timeout=30
    )

    assert create_response.status_code == 200

    note_id = create_response.json()["data"]["id"]

    delete_response = api_session.delete(
        f"{BASE_URL}/notes/{note_id}",
        headers=auth_headers,
        timeout=30
    )

    return {
        "id": note_id,
        "delete_response": delete_response
    }
