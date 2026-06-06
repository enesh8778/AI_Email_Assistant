from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class EmailRequest(BaseModel):
    email: str

@router.post("/create-event")
def create_event(data: EmailRequest):
    return {
        "message": "Event created successfully",
        "email": data.email
    }