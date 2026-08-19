from fastapi.testclient import TestClient

from main import app, generate_signature


client = TestClient(app)


def test_valid_webhook_is_accepted():
    payload = b'{"sku":"bahati_flour","quantity":19}'
    signature = generate_signature(payload)

    response = client.post(
        "/webhook",
        content=payload,
        headers={"X-Webhook-Signature": signature},
    )

    assert response.status_code == 200
    assert response.json() == {"status": "accepted"}


def test_invalid_signature_is_rejected():
    payload = b'{"sku":"bahati_flour","quantity":19}'

    response = client.post(
        "/webhook",
        content=payload,
        headers={"X-Webhook-Signature": "argstj43y6thh768unrwt345"},
    )

    assert response.status_code == 401


def test_modified_payload_is_rejected():
    original_payload = b'{"sku":"bahati_flour","quantity":19}'
    signature = generate_signature(original_payload)

    modified_payload = b'{"sku":"bahati_flour","quantity":9999}'

    response = client.post(
        "/webhook",
        content=modified_payload,
        headers={"X-Webhook-Signature": signature},
    )

    assert response.status_code == 401