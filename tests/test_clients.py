from app.models import AuditLog

def test_update_client_status(client, db_session):
    payload = {"status": "blocked"}
    response = client.put("/api/v1/clients/2/status", json=payload)
    
    assert response.status_code == 200
    assert response.json()["status"] == "blocked"

    audit_log = db_session.query(AuditLog).filter(AuditLog.action == "UPDATE_CLIENT_STATUS").first()
    assert audit_log is not None
    assert "изменен" in audit_log.details

def test_update_status_nonexistent_client(client):
    payload = {"status": "verified"}
    response = client.put("/api/v1/clients/999/status", json=payload)
    assert response.status_code == 404
    assert response.json()["detail"] == "Клиент не найден"