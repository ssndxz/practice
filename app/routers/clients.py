from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter(prefix="/api/v1/clients", tags=["Clients"])

@router.put("/{client_id}/status", response_model=schemas.ClientOut)
def update_client_status(client_id: int, status_data: schemas.ClientStatusUpdate, db: Session = Depends(database.get_db)):
    client = db.query(models.Client).filter(models.Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    
    old_status = client.status
    client.status = status_data.status
    
    db.add(models.AuditLog(
        action="UPDATE_CLIENT_STATUS",
        details=f"Статус клиента ID {client_id} изменен с '{old_status}' на '{client.status}'"
    ))
    db.commit()
    db.refresh(client)
    return client