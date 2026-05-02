import asyncio
import logging
import random
from ..config import settings

# All code was redacted due to NDA, but these stubs are for testing.
logger = logging.getLogger(__name__)

async def fetch_live_quotes(ticker: str) -> float:
    await asyncio.sleep(0.5)
    mock_price = round(random.uniform(50.0, 500.0), 2)
    logger.info(f"[STUB] Получена котировка {ticker}: ${mock_price}")
    return mock_price


async def process_fiat_deposit(client_id: int, amount: float, card_token: str) -> dict:
    await asyncio.sleep(1.2)
    logger.info(f"[STUB] Успешное пополнение счета клиента {client_id} на ${amount}")
    return {"status": "success", "transaction_id": f"MOCK_TX_{random.randint(1000, 9999)}"}


async def send_2fa_sms(phone_number: str, code: str) -> bool:
    await asyncio.sleep(0.3)
    print(f"\n[{'-'*40}]")
    print(f"[NDA STUB] SMS на номер {phone_number} | Ваш код: {code}")
    print(f"[{'-'*40}]\n")
    return True