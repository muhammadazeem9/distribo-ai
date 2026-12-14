
def test_api_v1_health(client):
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert data["version"] == "v1"
    assert data["message"] == "Distribo AI API V1 is operational."
