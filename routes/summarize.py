from fastapi import APIRouter
from app.services.summarizer import summarize_email

router = APIRouter()

@router.post("/summarize")
def summarize(data: dict):
    return {"summary": summarize_email(data["email"])}