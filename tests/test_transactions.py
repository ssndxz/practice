from app.models import AuditLog

def test_create_transaction(client):
    payload = {
        "client_id": 1,
        "asset_id": 1,
        "volume": 10,
        "execution_price": 150.5
    }
    response = client.post("/api/v1/transactions/", json=payload)
    assert response.status_code == 200
    assert response.json()["volume"] == 10
    
def test_get_transactions_list(client):
    response = client.get("/api/v1/transactions/")
    assert response.status_code == 200
    assert len(response.json()) >= 10

def test_generate_csv_report(client, db_session):
    response = client.post("/api/v1/transactions/report/generate")
    assert response.status_code == 200
    
    download_response = client.get("/api/v1/transactions/report/download")
    assert download_response.status_code == 200
    assert download_response.headers["content-type"] == "text/csv; charset=utf-8"
    
    audit_log = db_session.query(AuditLog).filter(AuditLog.action == "REPORT_GENERATED").first()
    assert audit_log is not None