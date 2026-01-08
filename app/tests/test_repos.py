import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_repo():
    response = client.post(
        "/repos/",
        json={"repo_url": "https://github.com/tiangolo/fastapi"}
    )
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["repo_name"] == "fastapi"
    assert "stars" in data


def test_get_repo():
    # First create repo
    create_response = client.post(
        "/repos/",
        json={"repo_url": "https://github.com/encode/starlette"}
    )
    repo_id = create_response.json()["id"]

    # Now get repo
    get_response = client.get(f"/repos/{repo_id}")
    assert get_response.status_code == 200
    assert get_response.json()["id"] == repo_id


def test_update_repo():
    # Create repo
    create_response = client.post(
        "/repos/",
        json={"repo_url": "https://github.com/pallets/flask"}
    )
    repo_id = create_response.json()["id"]

    # Update repo
    update_response = client.put(
        f"/repos/{repo_id}",
        json={"stars": 123, "description": "Updated via pytest"}
    )

    assert update_response.status_code == 200
    assert update_response.json()["stars"] == 123


def test_delete_repo():
    # Create repo
    create_response = client.post(
        "/repos/",
        json={"repo_url": "https://github.com/psf/requests"}
    )
    repo_id = create_response.json()["id"]

    # Delete repo
    delete_response = client.delete(f"/repos/{repo_id}")
    assert delete_response.status_code == 200

    # Confirm deletion
    get_response = client.get(f"/repos/{repo_id}")
    assert get_response.status_code == 404
