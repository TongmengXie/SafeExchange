"""
agent.py
---------
Minimal "agent" logic.

Right now this is intentionally rule-based so it runs with no external keys.
For the hackathon, you can swap this for a real LLM call (OpenAI, local model, etc.)
and keep the same interface.
"""

from typing import List
import re
from .models import EventIn, StructuredEvent

def extract_parties(text: str) -> List[str]:
    """
    Super naive party extraction:
    - look for capitalised words, simple emails, or @handles
    Replace with real NER / LLM logic later.
    """
    # Very basic patterns; feel free to replace
    emails = re.findall(r"[\w\.-]+@[\w\.-]+", text)
    handles = re.findall(r"@[A-Za-z0-9_]+", text)
    words = re.findall(r"\b[A-Z][a-z]+\b", text)  # capitalised words

    candidates = set(emails + handles + words)
    return list(candidates)

def summarise(text: str, event_type: str) -> str:
    """
    Very simple summary placeholder.
    Swap out with LLM for better quality.
    """
    prefix = {
        "accident": "Witnessed accident: ",
        "loan": "Loan/IOU record: ",
        "agreement": "Agreement recorded: ",
    }.get(event_type.lower(), "Event recorded: ")

    trimmed = text.strip()
    if len(trimmed) > 180:
        trimmed = trimmed[:177] + "..."
    return prefix + trimmed

def structure_event(event: EventIn) -> StructuredEvent:
    parties = extract_parties(event.raw_text)
    summary = summarise(event.raw_text, event.event_type)

    return StructuredEvent(
        event_type=event.event_type,
        timestamp=event.timestamp,
        location=event.location,
        parties=parties,
        summary=summary,
        raw_text=event.raw_text,
        media_urls=event.media_urls,
    )
