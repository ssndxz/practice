from fastapi import APIRouter, Depends, BackgroundTasks
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
import os
import csv
from .. import models, schemas, database

router = APIRouter(prefix="/api/v1/transactions", tags=["Transactions"])

REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_csv_report_background(db: Session):
    transactions = db.query(models.Transaction).all()
    file_path = f"{REPORTS_DIR}/latest_transactions.csv"
    
    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Клиент", "Тикер", "Объем", "Цена", "Дата"])
        for tx in transactions:
            client_name = tx.client.full_name if tx.client else "N/A"
            asset_ticker = tx.asset.ticker if tx.asset else "N/A"
            writer.writerow([tx.id, client_name, asset_ticker, tx.volume, tx.execution_price, tx.timestamp])
    
    db.add(models.AuditLog(action="REPORT_GENERATED", details=f"Создан отчет {file_path}"))
    db.commit()

@router.post("/", response_model=schemas.TransactionOut)
def create_transaction(tx: schemas.TransactionCreate, db: Session = Depends(database.get_db)):
    db_tx = models.Transaction(**tx.model_dump())
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    return db_tx

@router.get("/", response_model=List[schemas.TransactionOut])
def get_transactions(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return db.query(models.Transaction).offset(skip).limit(limit).all()

@router.post("/report/generate")
def start_report_generation(background_tasks: BackgroundTasks, db: Session = Depends(database.get_db)):
    background_tasks.add_task(generate_csv_report_background, db)
    db.add(models.AuditLog(action="REPORT_STARTED", details="Запрошена генерация CSV отчета"))
    db.commit()
    return {"message": "Генерация отчета началась."}

@router.get("/report/download")
def download_latest_report():
    file_path = f"{REPORTS_DIR}/latest_transactions.csv"
    if not os.path.exists(file_path):
        return {"error": "Отчет еще не готов или не был сгенерирован."}
    return FileResponse(path=file_path, filename="transactions_report.csv", media_type="text/csv")