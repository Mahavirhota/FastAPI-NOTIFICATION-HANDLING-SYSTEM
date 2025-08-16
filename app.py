from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI()

# === Simulated Notification Queue ===
notification_queue = []

# === User Preferences ===
user_preferences = {
    1: {"email": True, "sms": False, "push": True},
    2: {"email": True, "sms": True, "push": False},
}

# === Event Model ===
class NotificationEvent(BaseModel):
    user_id: int
    event: str
    order_id: Optional[int] = None
    message: str

# === Senders ===
def send_email(user_id: int, msg: str):
    print(f"[Email] Sent to user {user_id}: {msg}")

def send_sms(user_id: int, msg: str):
    print(f"[SMS] Sent to user {user_id}: {msg}")

def send_push(user_id: int, msg: str):
    print(f"[Push] Sent to user {user_id}: {msg}")

# === Core Notification Handler ===
def handle_notification(event: NotificationEvent):
    prefs = user_preferences.get(event.user_id, {})

    if prefs.get("email"):
        send_email(event.user_id, event.message)
    if prefs.get("sms"):
        send_sms(event.user_id, event.message)
    if prefs.get("push"):
        send_push(event.user_id, event.message)

# === API Endpoint ===
@app.post("/notify")
def notify(event: NotificationEvent, background_tasks: BackgroundTasks):
    notification_id = uuid.uuid4()
    print(f"[Event Received] Notification {notification_id} queued for user {event.user_id}")
    background_tasks.add_task(handle_notification, event)
    return {"status": "queued", "notification_id": str(notification_id)}