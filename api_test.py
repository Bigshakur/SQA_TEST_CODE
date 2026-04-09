import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"


# -----------------------------
# 1. FUNCTIONAL / UNIT TESTS
# -----------------------------

def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    print("GET ALL POSTS: PASSED")


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    print("GET SINGLE POST: PASSED")


# -----------------------------
# 2. NEGATIVE / ROBUSTNESS TESTS
# -----------------------------

def test_invalid_post():
    response = requests.get(f"{BASE_URL}/posts/9999")

    # API weakness: still returns 200
    if response.status_code == 200:
        print("INVALID POST: WEAK VALIDATION (returns 200)")
    else:
        print("INVALID POST: HANDLED PROPERLY")


def test_invalid_input():
    data = {"title": 12345}

    response = requests.post(f"{BASE_URL}/posts", json=data)

    if response.status_code == 201:
        print("INVALID INPUT: FAILED (no validation)")
    else:
        print("INVALID INPUT: PASSED")


# -----------------------------
# 3. CREATE OPERATION TEST
# -----------------------------

def test_create_post():
    data = {
        "title": "SQA Test",
        "body": "Testing API using Python",
        "userId": 1
    }

    response = requests.post(f"{BASE_URL}/posts", json=data)

    assert response.status_code == 201
    print("CREATE POST: PASSED")


# -----------------------------
# 4. NON-FUNCTIONAL (PERFORMANCE)
# -----------------------------

def test_response_time():
    start = time.time()
    response = requests.get(f"{BASE_URL}/posts")
    end = time.time()

    duration = end - start

    assert response.status_code == 200
    assert duration < 2

    print(f"RESPONSE TIME: PASSED ({duration:.2f}s)")


# -----------------------------
# 5. RUN ALL TESTS (AUTOMATION)
# -----------------------------

test_get_all_posts()
test_get_single_post()
test_invalid_post()
test_invalid_input()
test_create_post()
test_response_time()