"""
graph_store.py
----------------
Simple in-memory graph representation of events using NetworkX.

Each event is a node.
Edges can represent relationships (e.g., same party, same location, same day).
For now we just:
- add each event as a node
- store (StructuredEvent, tx_hash) in a dict
"""

from typing import Dict, Tuple, Optional
import networkx as nx
from .models import StructuredEvent

class GraphStore:
    def __init__(self):
        self.graph = nx.Graph()
        self._events: Dict[str, Tuple[StructuredEvent, str]] = {}
        self._counter = 0

    def _next_id(self) -> str:
        self._counter += 1
        return f"evt_{self._counter:06d}"

    def add_event(self, event: StructuredEvent, tx_hash: str) -> str:
        event_id = self._next_id()
        self.graph.add_node(event_id, event_type=event.event_type, tx_hash=tx_hash)

        # Simple relational edges:
        # - link events that share at least one party
        for existing_id, (existing_event, _) in self._events.items():
            if set(existing_event.parties) & set(event.parties):
                self.graph.add_edge(existing_id, event_id, relation="shared_party")

        self._events[event_id] = (event, tx_hash)
        return event_id

    def get_event(self, event_id: str) -> Optional[Tuple[StructuredEvent, str]]:
        return self._events.get(event_id)
