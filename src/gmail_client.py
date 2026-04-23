import os
import base64
import email
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly", "https://www.googleapis.com/auth/gmail.send"]


def get_gmail_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)


def build_query(days_back: int, labels: list[str], senders: list[str]) -> str:
    since = (datetime.now() - timedelta(days=days_back)).strftime("%Y/%m/%d")
    parts = [f"after:{since}"]
    if labels:
        parts.append(f"label:({' OR '.join(labels)})")
    if senders:
        parts.append(f"from:({' OR '.join(senders)})")
    return " ".join(parts)


def get_email_body(msg_payload) -> str:
    body = ""
    if msg_payload.get("body", {}).get("data"):
        body = base64.urlsafe_b64decode(msg_payload["body"]["data"]).decode("utf-8", errors="replace")
    elif "parts" in msg_payload:
        for part in msg_payload["parts"]:
            if part["mimeType"] == "text/plain" and part["body"].get("data"):
                body = base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8", errors="replace")
                break
        if not body:
            for part in msg_payload["parts"]:
                if part["mimeType"] == "text/html" and part["body"].get("data"):
                    body = base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8", errors="replace")
                    break
    return body[:8000]  # cap to avoid token overflow


def fetch_newsletters(service, days_back: int, labels: list[str], senders: list[str]) -> list[dict]:
    query = build_query(days_back, labels, senders)
    result = service.users().messages().list(userId="me", q=query, maxResults=30).execute()
    messages = result.get("messages", [])

    newsletters = []
    for msg_ref in messages:
        msg = service.users().messages().get(userId="me", id=msg_ref["id"], format="full").execute()
        headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
        newsletters.append({
            "id": msg_ref["id"],
            "subject": headers.get("Subject", "(sin asunto)"),
            "from": headers.get("From", ""),
            "date": headers.get("Date", ""),
            "body": get_email_body(msg["payload"]),
        })
    return newsletters


def send_email(service, sender: str, recipient: str, subject: str, html_body: str):
    message = email.message.EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content("Abre este email en un cliente que soporte HTML.")
    message.add_alternative(html_body, subtype="html")
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    service.users().messages().send(userId="me", body={"raw": raw}).execute()
