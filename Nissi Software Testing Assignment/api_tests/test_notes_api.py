
import requests

from conftest import BASE_URL


def test_01_valid_login(api_session, user_credentials):
    """Verify login using valid credentials."""

    response = api_session.post(
        f"{BASE_URL}/users/login",
        data=user_credentials,
        timeout=30
    )

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert body["message"] == "Login successful"
    assert body["data"]["token"]


def test_02_invalid_login(api_session, user_credentials):
    """Verify login fails with an incorrect password."""

    invalid_credentials = {
        "email": user_credentials["email"],
        "password": user_credentials["password"] + "_wrong"
    }

    response = api_session.post(
        f"{BASE_URL}/users/login",
        data=invalid_credentials,
        timeout=30
    )

    assert response.status_code == 401


def test_03_get_user_profile(api_session, auth_headers):
    """Verify authenticated user profile."""

    response = api_session.get(
        f"{BASE_URL}/users/profile",
        headers=auth_headers,
        timeout=30
    )

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert "id" in body["data"]
    assert "email" in body["data"]


def test_04_create_note(created_note):
    """Verify a new note is created successfully."""

    assert created_note["title"] == "Python API Automation Test"
    assert created_note["category"] == "Work"
    assert created_note["completed"] is False
    assert created_note["id"]


def test_05_get_all_notes(
    api_session, auth_headers, created_note
):
    """Verify all notes can be retrieved."""

    response = api_session.get(
        f"{BASE_URL}/notes",
        headers=auth_headers,
        timeout=30
    )

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert isinstance(body["data"], list)

    note_ids = [note["id"] for note in body["data"]]

    assert created_note["id"] in note_ids


def test_06_get_note_by_id(
    api_session, auth_headers, created_note
):
    """Verify retrieval of a note using its ID."""

    note_id = created_note["id"]

    response = api_session.get(
        f"{BASE_URL}/notes/{note_id}",
        headers=auth_headers,
        timeout=30
    )

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert body["data"]["id"] == note_id


def test_07_update_note(
    api_session, auth_headers, created_note
):
    """Verify updating an existing note."""

    note_id = created_note["id"]

    update_data = {
        "title": "Updated Python API Test",
        "description": "Note updated using Pytest",
        "completed": True,
        "category": "Work"
    }

    response = api_session.put(
         f"{BASE_URL}/notes/{note_id}",
         headers=auth_headers,
         json=update_data,
         timeout=30
    )
    print("PUT Status Code:", response.status_code)
    print("PUT Response Body:", response.text)

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert body["data"]["title"] == update_data["title"]
    assert body["data"]["completed"] is True



def test_08_update_note_status(api_session, auth_headers, created_note):
    """Verify updating note completion status."""

    note_id = created_note["id"]

    response = api_session.patch(
        f"{BASE_URL}/notes/{note_id}",
        headers=auth_headers,
        json={"completed": True},
        timeout=30
    )

    print("PATCH Status Code:", response.status_code)
    print("PATCH Response Body:", response.text)

    assert response.status_code == 200

    body = response.json()
    assert body["success"] is True
    assert body["data"]["completed"] is True


def test_09_delete_note(deleted_note):
    """Verify a note can be deleted."""

    response = deleted_note["delete_response"]

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert body["message"] == "Note successfully deleted"


def test_10_verify_deleted_note(
    api_session, auth_headers, deleted_note
):
    """Verify a deleted note is no longer retrievable."""

    note_id = deleted_note["id"]

    response = api_session.get(
        f"{BASE_URL}/notes/{note_id}",
        headers=auth_headers,
        timeout=30
    )

    assert response.status_code != 200, (
        "Deleted note was still retrievable."
    )

    body = response.json()

    assert body.get("success") is not True
