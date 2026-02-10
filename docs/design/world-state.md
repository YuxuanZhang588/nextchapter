# World State (draft)

## Requirements (M0)
- Persist: location, quest flags, key NPC states, inventory, agent notes
- Deterministic replay for debugging (event log)

## Suggested approach
- Event-sourced log (append-only JSONL)
- Materialized snapshot (JSON) for fast load
