from fastapi import APIRouter
from pydantic import BaseModel

from app.services.spam_detector import detect_spam

router = APIRouter()

class EmailRequest(BaseModel):
    email: str

@router.post("/detect-spam")
def spam_check(data: EmailRequest):

    result = detect_spam(data.email)

    return result