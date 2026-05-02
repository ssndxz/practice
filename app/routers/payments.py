from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .. import models, database
from ..services.integrations import process_fiat_deposit

router = APIRouter(prefix="/api/v1/payments", tags=["Payments"])

class DepositRequest(BaseModel):
    client_id: int
    amount: float
    card_token: str # In a real, this is a secure token from the frontend, not raw card data.

@router.post("/deposit")
async def deposit_funds(req: DepositRequest, db: Session = Depends(database.get_db)):
    client = db.query(models.Client).filter(models.Client.id == req.client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    # NDA: stub for testing.
    payment_result = await process_fiat_deposit(client.id, req.amount, req.card_token)
    
    if payment_result["status"] == "success":
        client.balance += req.amount
        
        db.add(models.AuditLog(action="FIAT_DEPOSIT", details=f"TxID: {payment_result['transaction_id']}, Amount: {req.amount}"))
        db.commit()
        
        return {"message": "Баланс успешно пополнен", "new_balance": client.balance}
    
    raise HTTPException(status_code=400, detail="Ошибка платежного шлюза")