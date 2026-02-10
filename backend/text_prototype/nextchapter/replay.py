from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from .world import apply_player_action, initial_world_state


def iter_events(events_path: Path) -> Iterable[Dict[str, Any]]:
    with events_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            yield json.loads(line)


def replay(events_path: Path, until: Optional[int] = None) -> Dict[str, Any]:
    state: Dict[str, Any] = initial_world_state()
    i = 0
    for ev in iter_events(events_path):
        if ev.get("type") == "player_action":
            apply_player_action(state, ev["action"])
            i += 1
            if until is not None and i >= until:
                break
    return state


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description="Replay a nextchapter text prototype run")
    p.add_argument("events", type=str, help="Path to events.jsonl")
    p.add_argument("--until", type=int, default=None, help="Replay only first N player actions")
    p.add_argument("--diff", action="store_true", help="Compare replayed state to recorded state.json if present")
    args = p.parse_args(argv)

    events_path = Path(args.events)
    if not events_path.exists():
        raise SystemExit(f"events not found: {events_path}")

    state = replay(events_path, until=args.until)
    print(json.dumps(state, ensure_ascii=False, indent=2))

    if args.diff:
        state_path = events_path.parent / "state.json"
        if state_path.exists():
            recorded = json.loads(state_path.read_text(encoding="utf-8"))
            ok = recorded == state
            print("\nDIFF:")
            print("  state.json matches replay:" + (" YES" if ok else " NO"))
            if not ok:
                print("  (If NO, we need to ensure event semantics and snapshots align.)")
        else:
            print("\nDIFF:")
            print(f"  state.json not found next to events: {state_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
