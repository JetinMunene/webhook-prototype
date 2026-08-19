import hashlib
import hmac

from fastapi import FastAPI, Header, HTTPException, Request


app = FastAPI()

SECRET = b"my-secret-key"


def generate_signature(payload: bytes) -> str:
    return hmac.new(
        SECRET,
        payload,
        hashlib.sha256,
    ).hexdigest()


def verify_signature(payload: bytes, signature: str) -> bool:
    expected = generate_signature(payload)

    return hmac.compare_digest(expected, signature)


@app.post("/webhook")
async def webhook(
    request: Request,
    x_webhook_signature: str = Header(...)
):
    payload = await request.body()

    if not verify_signature(payload, x_webhook_signature):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature",
        )

    return {"status": "accepted"}