"""API tests for the JSONPlaceholder users endpoint.

Uses only the Python standard library so the file runs standalone
with pytest, without extra fixtures or dependencies.
"""

import json
import urllib.error
import urllib.request

import pytest

API_BASE_URL = "https://jsonplaceholder.typicode.com"


def _get_json(path):
    request = urllib.request.Request(
        f"{API_BASE_URL}{path}", headers={"Accept": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        return error.code, None


@pytest.mark.api
def test_get_single_user_returns_contact_fields():
    status, data = _get_json("/users/1")
    assert status == 200
    assert data["id"] == 1
    assert isinstance(data["name"], str) and data["name"]
    assert "@" in data["email"]
    assert isinstance(data["address"], dict)
    assert data["address"]["city"]


@pytest.mark.api
def test_get_missing_user_returns_404():
    status, _ = _get_json("/users/99999")
    assert status == 404


@pytest.mark.api
def test_get_users_returns_unique_ids_and_emails():
    status, data = _get_json("/users")
    assert status == 200
    assert isinstance(data, list) and data
    assert len({user["id"] for user in data}) == len(data)
    assert all("@" in user["email"] for user in data)

@pytest.mark.api
def test_get_posts_filtered_by_user():
    status, data = _get_json("/posts?userId=1")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(post["userId"] == 1 for post in data)
    assert all(post["title"] and post["body"] for post in data)






@pytest.mark.api
def test_get_photos_filtered_by_album():
    status, data = _get_json("/photos?albumId=1")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(photo["albumId"] == 1 for photo in data)
    assert all(photo["url"].startswith("http") for photo in data)
    assert all(photo["thumbnailUrl"].startswith("http") for photo in data)






@pytest.mark.api
def test_get_comments_for_post_belong_to_post():
    status, data = _get_json("/posts/1/comments")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(comment["postId"] == 1 for comment in data)
    assert all("@" in comment["email"] for comment in data)



@pytest.mark.api
def test_get_todos_filtered_by_user():
    status, data = _get_json("/todos?userId=1")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(todo["userId"] == 1 for todo in data)
    assert all(isinstance(todo["completed"], bool) for todo in data)



@pytest.mark.api
def test_get_albums_filtered_by_user():
    status, data = _get_json("/albums?userId=2")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(album["userId"] == 2 for album in data)
    assert all(album["title"] for album in data)



@pytest.mark.api
def test_get_completed_todos_filtered_by_user():
    status, data = _get_json("/todos?userId=1&completed=true")
    assert status == 200
    assert isinstance(data, list) and data
    assert all(todo["userId"] == 1 for todo in data)
    assert all(todo["completed"] is True for todo in data)
