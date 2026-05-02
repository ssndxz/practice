from app.models import Client, AuditLog

def test_deposit_success(client, db_session):
    initial_balance = db_session.query(Client).filter(Client.id == 3).first().balance

    payload = {
        "client_id": 3,
        "amount": 500.0,
        "card_token": "tok_test_success"
    }
    response = client.post("/api/v1/payments/deposit", json=payload)
    
    assert response.status_code == 200
    assert response.json()["new_balance"] == initial_balance + 500.0
    
    audit_log = db_session.query(AuditLog).filter(AuditLog.action == "FIAT_DEPOSIT").first()
    assert audit_log is not None

def test_deposit_client_not_found(client):
    payload = {"client_id": 999, "amount": 100.0, "card_token": "tok_123"}
    response = client.post("/api/v1/payments/deposit", json=payload)
    assert response.status_code == 404