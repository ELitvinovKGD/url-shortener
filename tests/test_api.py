from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# тест эндпоинта сокращения ссылки и возврата короткого id c проверкой кликов
def test_create_short_link():
    response = client.post("/shorten", json={"url": "https://www.google.com"})

    assert response.status_code == 200

    data = response.json()
    assert "short_id" in data
    assert data["clicks"] == 0


# тест эндпоинта редиректа по короткой ссылке и счетчика кликов
def test_redirect_and_clicks():
    create_response = client.post("/shorten", json={"url": "https://www.google.com"})
    short_id = create_response.json()["short_id"]

    redirect_response = client.get(f"/{short_id}", follow_redirects=False)
    assert redirect_response.status_code in (302, 307)

    stats_response = client.get(f"/stats/{short_id}")
    data = stats_response.json()
    assert data["clicks"] == 1


# тест эндпоинта статиски по короткой ссылке
def test_get_link_stats():
    create_response = client.post("/shorten", json={"url": "https://www.google.com"})
    short_id = create_response.json()["short_id"]

    for _ in range(3):
        client.get(f"/{short_id}")

    stats_response = client.get(f"/stats/{short_id}")
    data = stats_response.json()
    assert data["clicks"] == 3
