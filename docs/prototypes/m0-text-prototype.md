# M0 Text Prototype

## Purpose
A minimal, offline, deterministic vertical slice that proves the core loop:
**player explores → agent proposes → player chooses/acts → world state updates → log/replay**.

This is intentionally *not* tied to any engine yet.

## Run

```bash
cd backend/text_prototype
python3 -m nextchapter.main
```

Artifacts:
- `backend/text_prototype/runs/<run_id>/events.jsonl` (append-only event log)
- `backend/text_prototype/runs/<run_id>/state.json` (materialized snapshot)

## Design notes
- The companion agent is rule-based in M0 to keep the slice runnable without keys.
- Replace `CompanionAgent.suggest()` with an LLM-backed policy later.
- Keep the interface stable so the engine/client can swap in.
