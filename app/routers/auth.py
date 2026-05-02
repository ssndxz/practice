from fastapi import APIRouter
from pydantic import BaseModel
import random
from ..services.integrations import send_2fa_sms

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])

class TwoFactorRequest(BaseModel):
    phone_number: str

@router.post("/request-2fa")
async def request_2fa_code(req: TwoFactorRequest):
    verification_code = str(random.randint(100000, 999999))
    await send_2fa_sms(req.phone_number, verification_code)
    # In a real app, we would not return the code in the response. This is just for testing purposes.
    return {"message": "Код отправлен на указанный номер телефона", "code": verification_code} 