from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import EventIn, EventOut
from .agent import structure_event
from .neo_client import NeoClient
from .graph_store import GraphStore

app = FastAPI(title="ProofWeaver API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

neo_client = NeoClient()
graph_store = GraphStore()

@app.get("/")
async def read_root():
    return {"message": "ProofWeaver API is running"}

@app.post("/submit", response_model=EventOut)
async def submit_event(event: EventIn):
    structured = structure_event(event)
    tx_hash = neo_client.write_event(structured)
    event_id = graph_store.add_event(structured, tx_hash)
    return EventOut(
        event_id=event_id,
        tx_hash=tx_hash,
        structured_event=structured
    )

@app.get("/events/{event_id}", response_model=EventOut)
async def get_event(event_id: str):
    stored = graph_store.get_event(event_id)
    if stored is None:
        return {"detail": "Event not found"}
    structured, tx_hash = stored
    return EventOut(event_id=event_id, tx_hash=tx_hash, structured_event=structured)
