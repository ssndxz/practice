from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database
from ..services.integrations import fetch_live_quotes

router = APIRouter(prefix="/api/v1/assets", tags=["Assets"])

@router.get("/prices", response_model=List[schemas.AssetOut])
def get_asset_prices(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return db.query(models.Asset).offset(skip).limit(limit).all()

@router.post("/{asset_id}/sync-price")
async def sync_asset_price(asset_id: int, db: Session = Depends(database.get_db)):
    asset = db.query(models.Asset).filter(models.Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Актив не найден")
    
    new_price = await fetch_live_quotes(asset.ticker)
    asset.current_price = new_price
    db.commit()
    db.refresh(asset)
    return {"message": "Цена обновлена", "ticker": asset.ticker, "new_price": new_price}