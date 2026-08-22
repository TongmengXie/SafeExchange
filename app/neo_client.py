"""
neo_client.py
--------------
Stub Neo client.

In production / a more advanced demo, you would:
- connect to a Neo RPC endpoint
- sign transactions with a wallet
- call a smart contract method that stores a hash + metadata

For hackathon demo purposes, we just fake a tx hash and log the call.
"""

import hashlib
import json
from datetime import datetime, timezone
from .models import StructuredEvent

class NeoClient:
    def __init__(self):
        # Put real config here:
        # self.rpc_url = "https://..."
        # self.wallet_address = "..."
        pass

    def write_event(self, event: StructuredEvent) -> str:
        """
        Simulate writing an event to Neo by hashing its JSON representation
        plus a timestamp. In a real implementation, this would:
        - create a transaction
        - call a smart contract
        - return the on-chain tx hash
        """
        payload = {
            "event_type": event.event_type,
            "timestamp": event.timestamp.isoformat(),
            "summary": event.summary,
            "parties": event.parties,
            "location": event.location.model_dump() if event.location else None,
            "media_urls": event.media_urls,
        }
        raw = json.dumps(payload, sort_keys=True).encode("utf-8")
        salt = datetime.now(timezone.utc).isoformat().encode("utf-8")
        digest = hashlib.sha256(raw + salt).hexdigest()
        # In real life, this would be the tx hash returned by Neo.
        print(f"[NeoClient] Simulated write_event with hash={digest}")
        return digest
