from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from .database import Base

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    status = Column(String, default="pending") 
    balance = Column(Float, default=0.0)

    transactions = relationship("Transaction", back_populates="client")

class Asset(Base):
    __tablename__ = "assets"
    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, unique=True, index=True)
    asset_type = Column(String) 
    current_price = Column(Float)

    transactions = relationship("Transaction", back_populates="asset")

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    asset_id = Column(Integer, ForeignKey("assets.id"))
    volume = Column(Integer) 
    execution_price = Column(Float)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    client = relationship("Client", back_populates="transactions")
    asset = relationship("Asset", back_populates="transactions")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    action = Column(String, index=True) 
    details = Column(Text)              
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))