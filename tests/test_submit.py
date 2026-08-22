import httpx
import pytest
from app.main import app

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_submit_event():
    payload = {
        "event_type": "accident",
        "raw_text": "I saw Alice hit Bob's car near the station.",
        "timestamp": "2025-12-06T11:32:00Z",
        "location": {
            "lat": 51.5074,
            "lon": -0.1278,
            "description": "Near Trafalgar Square"
        },
        "media_urls": []
    }

    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.post("/submit", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "event_id" in data
    assert "tx_hash" in data
    assert data["structured_event"]["event_type"] == "accident"
