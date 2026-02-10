# Text Prototype (M0)

Run (no deps):

```bash
cd backend/text_prototype
python3 -m nextchapter.main
```

What you get:
- One scene
- One quest with 2+ viable solutions
- One agent companion that proposes plans and reacts
- Event-sourced log (`runs/<run_id>/events.jsonl`) + snapshot (`state.json`)

Replay/inspect a run:

```bash
python3 -m nextchapter.replay runs/<run_id>/events.jsonl --diff
```
