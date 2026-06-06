from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import summarize, reply, calendar, google_calendar, spam

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Email Assistant Running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(summarize.router)
app.include_router(reply.router)
app.include_router(calendar.router)
app.include_router(google_calendar.router)
app.include_router(spam.router)