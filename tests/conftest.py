import pytest
import os
import random
from faker import Faker
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Client, Asset, Transaction

fake = Faker("ru_RU")

SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test_broker.db"
engine = create_engine(SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="module")
def client():
    """Фикстура для имитации HTTP запросов"""
    with TestClient(app) as c:
        yield c

@pytest.fixture()
def db_session():
    """Фикстура для прямого доступа к БД внутри тестов (например, чтобы проверить аудит)"""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture(autouse=True)
def setup_and_teardown_db():
    """Эта фикстура сама запускается перед КАЖДЫМ тестом, наполняет БД и потом чистит её"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    
    for _ in range(10):
        db.add(Client(
            full_name=fake.name(),
            status=random.choice(["pending", "verified", "blocked"]),
            balance=round(random.uniform(100.0, 5000.0), 2)
        ))
    
    for _ in range(10):
        db.add(Asset(
            ticker=fake.lexify(text='????').upper(), 
            asset_type=random.choice(["security", "commodity"]),
            current_price=round(random.uniform(10.0, 1500.0), 2)
        ))
    db.commit()

    for _ in range(10):
        db.add(Transaction(
            client_id=random.randint(1, 10),
            asset_id=random.randint(1, 10),
            volume=random.randint(1, 50),
            execution_price=round(random.uniform(10.0, 1500.0), 2)
        ))
    db.commit()
    db.close()
    
    yield
    
    Base.metadata.drop_all(bind=engine)
    if os.path.exists("reports/latest_transactions.csv"):
        os.remove("reports/latest_transactions.csv")