from fastapi import APIRouter
from pydantic import BaseModel

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

import datetime
import os
import re

router = APIRouter()

SCOPES = ['https://www.googleapis.com/auth/calendar']


class EmailRequest(BaseModel):
    email: str


@router.post("/create-event")
def create_event(data: EmailRequest):

    email_text = data.email

    # -------- Extract Date --------
    date_match = re.search(r'(\d{1,2})(st|nd|rd|th)?\s+(May|June|July|August|September|October|November|December|January|February|March|April)', email_text, re.IGNORECASE)

    # -------- Extract Time --------
    time_match = re.search(r'(\d{1,2}:\d{2}\s?[APMapm]{2}).*?(\d{1,2}:\d{2}\s?[APMapm]{2})', email_text)

    if not date_match or not time_match:
        return {"message": "Date or Time not found in email"}

    # Convert extracted date
    day = int(date_match.group(1))
    month = date_match.group(3)

    current_year = datetime.datetime.now().year

    start_time_str = time_match.group(1)
    end_time_str = time_match.group(2)

    # Create datetime objects
    start_datetime = datetime.datetime.strptime(
        f"{day} {month} {current_year} {start_time_str}",
        "%d %B %Y %I:%M %p"
    )

    end_datetime = datetime.datetime.strptime(
        f"{day} {month} {current_year} {end_time_str}",
        "%d %B %Y %I:%M %p"
    )

    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    else:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json",
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("calendar", "v3", credentials=creds)

    event = {
        "summary": "Email Event",
        "description": email_text,

        "start": {
            "dateTime": start_datetime.isoformat(),
            "timeZone": "Asia/Kolkata",
        },

        "end": {
            "dateTime": end_datetime.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
    }

    service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    return {
        "message": "Event created successfully"
    }