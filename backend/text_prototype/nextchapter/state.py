from __future__ import annotations

import json
import os
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, Optional


@dataclass
class RunPaths:
    run_id: str
    root: Path
    events_path: Path
    state_path: Path


def new_run_paths(base_dir: str = "runs") -> RunPaths:
    run_id = time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:6]
    root = Path(base_dir) / run_id
    root.mkdir(parents=True, exist_ok=True)
    return RunPaths(
        run_id=run_id,
        root=root,
        events_path=root / "events.jsonl",
        state_path=root / "state.json",
    )


def append_event(events_path: Path, event: Dict[str, Any]) -> None:
    event = dict(event)
    event.setdefault("ts", time.time())
    with events_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def save_state(state_path: Path, state: Dict[str, Any]) -> None:
    tmp = state_path.with_suffix(".json.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    os.replace(tmp, state_path)
