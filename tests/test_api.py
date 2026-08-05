def test_home_endpoint():

    from fastapi.testclient import TestClient
    from backend.main import app

    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200