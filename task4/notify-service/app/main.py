import logging
import time

import httpx
from fastapi import BackgroundTasks, FastAPI, Request
from pydantic import BaseModel, EmailStr
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("notify")

# Rate limiter (per IP)
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="Notification Service")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


class EmailRequest(BaseModel):
    to: EmailStr
    subject: str
    body: str


class WebhookRequest(BaseModel):
    url: str
    payload: dict


# ---------- Background job functions ----------
def send_email(to: str, subject: str, body: str):
    logger.info(f"Sending email to {to} ...")
    time.sleep(5)  # simulate slow SMTP call
    logger.info(f"Email sent to {to} | subject: {subject}")


def dispatch_webhook(url: str, payload: dict):
    try:
        r = httpx.post(url, json=payload, timeout=10)
        logger.info(f"Webhook {url} -> {r.status_code}")
    except Exception as e:
        logger.error(f"Webhook failed: {e}")


# ---------- Routes ----------
@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notify/email", status_code=202)
@limiter.limit("5/minute")
def notify_email(request: Request, data: EmailRequest, bg: BackgroundTasks):
    bg.add_task(send_email, data.to, data.subject, data.body)
    return {"message": "Email queued", "to": data.to}


@app.post("/notify/webhook", status_code=202)
@limiter.limit("5/minute")
def notify_webhook(request: Request, data: WebhookRequest, bg: BackgroundTasks):
    bg.add_task(dispatch_webhook, data.url, data.payload)
    return {"message": "Webhook queued", "url": data.url}