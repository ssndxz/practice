def test_get_assets_list(client):
    response = client.get("/api/v1/assets/prices")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 10 
    assert "ticker" in data[0]

def test_sync_asset_price_success(client):
    response = client.post("/api/v1/assets/1/sync-price")
    assert response.status_code == 200
    assert "new_price" in response.json()
    assert response.json()["message"] == "Цена обновлена"

def test_sync_asset_price_not_found(client):
    response = client.post("/api/v1/assets/999/sync-price")
    assert response.status_code == 404
    assert response.json()["detail"] == "Актив не найден"