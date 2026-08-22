# ProofWeaver

> Moving instances or inspecting the project? Start with
> [`HANDOFF.md`](HANDOFF.md). The machine-readable file/dependency map is
> [`artifact-lineage.csv`](artifact-lineage.csv). In particular, the current
> prototype has **no durable raw-output store**; submitted events live only in
> process memory.

ProofWeaver is a minimal prototype for an agentic witness / commitment recorder built for the Scoop x Encode AI hackathon.

It lets a user submit an incident or social commitment (voice/text/etc., but here modelled as JSON),
passes it through an "agent" that structures the data, and then simulates writing a transaction
to Neo (or any chain) plus updating an in-memory event graph.

This is intentionally lightweight so you can:

- Run it locally with FastAPI / Uvicorn
- Extend the `neo_client.py` to talk to real Neo nodes or smart contracts
- Plug in a real LLM in `agent.py`
- Add a frontend or mobile wrapper

## Project structure

```text
proofweaver/
  app/
    main.py         # FastAPI app & endpoints
    models.py       # Pydantic models for requests/responses
    agent.py        # Agent logic to structure events
    neo_client.py   # Stub client to "write" transactions on Neo
    graph_store.py  # Simple in-memory graph (NetworkX)
  tests/
    test_submit.py  # Very basic test of the /submit endpoint
  requirements.txt
  README.md
```

## Quickstart

```bash
uv sync --locked --dev
uv run uvicorn app.main:app --reload
```

Then open: http://127.0.0.1:8000/docs

## Example cURL

```bash
curl -X POST "http://127.0.0.1:8000/submit" \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "accident",
    "raw_text": "I saw a car accident at the junction, a red car hit a cyclist.",
    "timestamp": "2025-12-06T11:32:00Z",
    "location": {
      "lat": 51.5074,
      "lon": -0.1278,
      "description": "Near Trafalgar Square"
    },
    "media_urls": []
  }'
```

You will get back:

- A structured representation of the event
- A fake "transaction hash" from the Neo client stub
- An internal event_id you can later query

## Notes

- **No real keys or RPC endpoints are included.** You must plug those into `neo_client.py`.
- The "agent" is currently rule-based for safety. Swap in OpenAI or any LLM provider.
- The graph is an in-memory NetworkX graph to help you prototype the graph bounty angle quickly.
