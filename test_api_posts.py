import requests 

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_ok():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data

def test_get_post_not_found():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=10)
    assert response.status_code == 404
    data = response.json()
    assert data == {}
