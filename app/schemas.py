from pydantic import BaseModel, ConfigDict
from datetime import datetime

class AssetBase(BaseModel):
    ticker: str
    asset_type: str
    current_price: float

class AssetOut(AssetBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ClientStatusUpdate(BaseModel):
    status: str

class ClientOut(BaseModel):
    id: int
    full_name: str
    status: str
    balance: float
    model_config = ConfigDict(from_attributes=True)

class TransactionCreate(BaseModel):
    client_id: int
    asset_id: int
    volume: int
    execution_price: float

class TransactionOut(BaseModel):
    id: int
    client_id: int
    asset_id: int
    volume: int
    execution_price: float
    timestamp: datetime
    model_config = ConfigDict(from_attributes=True)