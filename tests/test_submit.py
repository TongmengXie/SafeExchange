from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_submit_event():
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

    resp = client.post("/submit", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "event_id" in data
    assert "tx_hash" in data
    assert data["structured_event"]["event_type"] == "accident"
