from fastapi import APIRouter
from app.services.reply_generator import generate_reply

router = APIRouter()

@router.post("/reply")
def reply(data: dict):
    return {
        "reply": generate_reply(data["email"])
    }