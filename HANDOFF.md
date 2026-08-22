# ProofWeaver repository handoff

This file is the starting point for anyone moving, running, or inspecting this
repository. For a machine-readable inventory, see [`artifact-lineage.csv`](artifact-lineage.csv).

## Can the current instance be deleted?

**The Git repository can be recreated from `origin/main`, but the instance is
not the source of any durable application results.** At the time of this audit:

- `main` matched `origin/main` at commit `86c20b7`.
- the working tree was clean before these handoff/environment files were added;
- no judge configuration, target-model configuration, evaluation pipeline,
  checkpoints, datasets, result files, or raw-output files existed in this
  checkout;
- the application stores submitted events only in the memory of the running
  Python process (`GraphStore._events`); and
- the simulated Neo transaction hash is returned by the API and printed to
  stdout, but is not written to disk or to a blockchain.

Consequently, stopping or deleting a running instance loses all submitted
events and any stdout logs not captured by the infrastructure. Before deleting
the machine, push/transfer the changes listed by `git status`, and separately
copy any provider-level volumes, snapshots, shell logs, or data outside this
repository if they matter. Repository inspection cannot prove that external
locations are empty.

There is currently no notion of "principle consistency across judges" or
"target models" in this codebase. If those assets were expected, locate and
archive the other project/directory/volume before deleting the instance.

## Hardware sizing

The current code performs rule-based regular-expression processing and runs a
small FastAPI service. It does not load or call a local ML model.

- **GPU/VRAM:** no GPU required; 0 GB VRAM.
- **RAM:** 1 GB is enough for development; 2 GB is a comfortable minimum.
- **Disk:** the checkout is under 1 MB. Allow 2 GB for the OS-independent Python
  environment/caches, or 10 GB for comfortable development and logs.

A stronger GPU only becomes necessary after adding a local model. Size that
machine from the actual model weights, quantization, context length, batch size,
and inference engine; this repository provides no model specification from
which a responsible VRAM estimate can be made.

## Usage and execution flow

Install the locked environment and run the API:

```bash
uv sync --locked --dev
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
uv run pytest
```

Request flow:

```text
POST /submit
  -> app/main.py:submit_event
  -> app/agent.py:structure_event
  -> app/neo_client.py:write_event       (returns a simulated hash)
  -> app/graph_store.py:add_event        (stores event in RAM)
  -> JSON EventOut response

GET /events/{event_id}
  -> app/graph_store.py:get_event         (reads RAM only)
  -> JSON EventOut response
```

`tests/test_submit.py` exercises the POST flow through FastAPI's test client.
No build step or generated source files exist.

## Where are the raw outputs?

There is **no raw-output directory or durable output file** in the current
implementation.

- Raw user input is the `raw_text` field of `EventIn`.
- While the server is alive, it is retained inside the `StructuredEvent` held by
  the process-local `GraphStore._events` dictionary.
- It is also echoed in the `/submit` response and later by
  `/events/{event_id}`.
- On process restart, all events disappear.
- Simulated transaction hashes appear in responses and stdout only.

Do not treat this prototype as an evidence store. Durability requires adding a
database/object store and explicit export/backup behavior.

## Environment reproducibility

`pyproject.toml` is the dependency declaration and `uv.lock` is the resolved
lock file. Use `uv sync --locked`; do not reconstruct the environment from the
packages globally installed on a machine. `requirements.txt` remains as the
legacy minimal dependency list, but it is not locked.

No secrets, wallet keys, RPC endpoints, environment variables, or external
services are configured. `NeoClient` is a local stub.

## Migration checklist

1. Run `git status --short` and commit/push or otherwise copy every intended
   change, including this document, `artifact-lineage.csv`, `pyproject.toml`,
   and `uv.lock`.
2. Check for data outside the checkout (mounted volumes, home-directory files,
   service logs, notebooks, and cloud-provider snapshots).
3. If the API has been used, assume its in-memory events will be lost; export
   them before shutdown if they matter (there is no exporter yet).
4. Clone the repository on the new instance and run `uv sync --locked --dev`.
5. Run `uv run pytest`, then start the API and make a test submission.
6. Only then delete the old instance.

