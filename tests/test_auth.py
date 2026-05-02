def test_request_2fa(client):
    payload = {"phone_number": "+77011234567"}
    response = client.post("/api/v1/auth/request-2fa", json=payload)
    
    assert response.status_code == 200
    assert "отправлен" in response.json()["message"]