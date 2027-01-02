from playwright.sync_api import APIRequestContext

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_incomplete_todos_are_all_unfinished(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/todos", params={"completed": "false"})

    assert response.ok
    todos = response.json()
    assert todos
    assert all(todo["completed"] is False for todo in todos)
    assert all("title" in todo and "userId" in todo for todo in todos)


def test_nested_user_posts_belong_to_that_user(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/1/posts")

    assert response.ok
    posts = response.json()
    assert posts
    assert all(post["userId"] == 1 for post in posts)
    assert all(post["title"] and post["body"] for post in posts)

def test_post_comments_belong_to_that_post(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/posts/1/comments")

    assert response.ok
    comments = response.json()
    assert comments
    assert all(comment["postId"] == 1 for comment in comments)
    assert all("@" in comment["email"] for comment in comments)



def test_nested_user_albums_belong_to_that_user(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/1/albums")

    assert response.ok
    albums = response.json()
    assert albums
    assert all(album["userId"] == 1 for album in albums)
    assert all(album["title"] for album in albums)



def test_album_photos_belong_to_that_album(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/albums/1/photos")

    assert response.ok
    photos = response.json()

    assert photos
    assert all(photo["albumId"] == 1 for photo in photos)
    assert all(photo["url"] and photo["thumbnailUrl"] for photo in photos)


def test_unknown_user_posts_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/9999/posts")

    assert response.status == 200
    assert response.json() == []



def test_todos_filtered_by_user_and_completed_together(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/todos", params={"userId": "1", "completed": "true"})
    assert response.ok
    todos = response.json()
    assert todos
    assert all(todo["userId"] == 1 and todo["completed"] is True for todo in todos)



def test_posts_filtered_by_user_query_param(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/posts", params={"userId": "2"})
    assert response.ok
    posts = response.json()
    assert posts
    assert all(post["userId"] == 2 for post in posts)
    assert len({post["id"] for post in posts}) == len(posts)



def test_comments_filtered_by_post_query_param(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/comments", params={"postId": "2"})
    assert response.ok
    comments = response.json()
    assert comments
    assert all(comment["postId"] == 2 for comment in comments)
    assert all(comment["body"] for comment in comments)



def test_albums_filtered_by_user_query_param(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/albums", params={"userId": "2"})
    assert response.ok
    albums = response.json()
    assert albums
    assert all(album["userId"] == 2 for album in albums)
    assert all(album["title"] for album in albums)



def test_photos_filtered_by_album_query_param(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/photos", params={"albumId": "2"})
    assert response.ok
    photos = response.json()
    assert photos
    assert all(photo["albumId"] == 2 for photo in photos)



def test_users_filtered_by_username_returns_one_user(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users", params={"username": "Bret"})

    assert response.ok
    users = response.json()
    assert len(users) == 1
    assert users[0]["id"] == 1
    assert users[0]["username"] == "Bret"
    assert "@" in users[0]["email"]


def test_nested_user_todos_belong_to_that_user(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/2/todos")

    assert response.ok
    todos = response.json()
    assert todos
    assert all(todo["userId"] == 2 for todo in todos)
    assert all(isinstance(todo["completed"], bool) for todo in todos)
    assert len({todo["id"] for todo in todos}) == len(todos)











def test_photos_for_unknown_album_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/albums/99999/photos")

    assert response.ok
    assert response.json() == []



def test_comments_for_unknown_post_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/posts/99999/comments")

    assert response.ok
    assert response.json() == []


def test_todos_for_unknown_user_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/99999/todos")

    assert response.ok
    assert response.json() == []






def test_albums_for_unknown_user_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users/99999/albums")

    assert response.ok
    assert response.json() == []



def test_users_filtered_by_unknown_username_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(
        f"{BASE_URL}/users", params={"username": "no-such-user-xyz"}
    )

    assert response.ok
    assert response.json() == []



def test_completed_todos_are_all_completed(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/todos", params={"completed": "true"})

    assert response.ok
    todos = response.json()
    assert todos
    assert all(todo["completed"] is True for todo in todos)



def test_user_todo_completion_counts_add_up(playwright):
    request: APIRequestContext = playwright.request.new_context()
    all_response = request.get(f"{BASE_URL}/users/1/todos")
    completed_response = request.get(
        f"{BASE_URL}/todos", params={"userId": 1, "completed": "true"}
    )
    incomplete_response = request.get(
        f"{BASE_URL}/todos", params={"userId": 1, "completed": "false"}
    )

    assert all_response.ok
    assert completed_response.ok
    assert incomplete_response.ok
    assert len(completed_response.json()) + len(incomplete_response.json()) == len(
        all_response.json()
    )


def test_photos_filtered_by_unknown_album_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/photos", params={"albumId": 99999})
    assert response.ok
    assert response.json() == []



def test_users_filtered_by_email_returns_one_user(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(
        f"{BASE_URL}/users", params={"email": "Sincere@april.biz"}
    )
    assert response.ok
    users = response.json()
    assert len(users) == 1
    assert users[0]["username"] == "Bret"



def test_comments_filtered_by_unknown_post_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/comments", params={"postId": 99999})
    assert response.ok
    assert response.json() == []


def test_albums_filtered_by_unknown_user_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/albums", params={"userId": 99999})
    assert response.ok
    assert response.json() == []



def test_todos_filtered_by_unknown_user_returns_empty_list(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/todos", params={"userId": 99999})
    assert response.ok
    assert response.json() == []



def test_all_post_ids_are_unique(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/posts")
    assert response.ok
    posts = response.json()
    post_ids = [post["id"] for post in posts]
    assert len(post_ids) == len(set(post_ids))


def test_all_user_ids_are_unique(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/users")
    assert response.ok
    users = response.json()
    assert len(users) > 0
    user_ids = [user["id"] for user in users]
    assert len(user_ids) == len(set(user_ids))
    for user in users:
        assert user["username"]
        assert "@" in user["email"]













def test_all_album_ids_are_unique(playwright):
    request: APIRequestContext = playwright.request.new_context()
    response = request.get(f"{BASE_URL}/albums")
    assert response.ok
    albums = response.json()
    assert len(albums) > 0
    album_ids = [album["id"] for album in albums]
    assert len(album_ids) == len(set(album_ids))
    assert all(album["title"] for album in albums)
