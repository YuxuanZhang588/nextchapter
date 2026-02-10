from __future__ import annotations

import json
from typing import Any, Dict, List

from .agent import CompanionAgent
from .state import append_event, new_run_paths, save_state
from .world import apply_player_action, initial_world_state, render_step


def _print_choices(choices) -> None:
    for i, c in enumerate(choices, start=1):
        print(f"  {i}. {c.label}")


def _read_choice(n: int) -> int:
    while True:
        try:
            raw = input("> ").strip()
        except EOFError:
            # Graceful exit for non-interactive runs/tests.
            raise SystemExit(0)
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= n:
                return idx
        print(f"Enter a number 1-{n}.")


def main() -> None:
    paths = new_run_paths()
    state: Dict[str, Any] = initial_world_state()
    agent = CompanionAgent()

    append_event(paths.events_path, {"type": "run_start", "run_id": paths.run_id})
    save_state(paths.state_path, state)

    print("nextchapter — M0 text prototype")
    print(f"Run: {paths.run_id}")
    print("(Logs saved under backend/text_prototype/runs/)\n")

    while True:
        step = render_step(state)

        suggestion = agent.suggest(state)
        if suggestion.proposed_actions:
            print(f"\n[{agent.name}] Suggestion: {suggestion.title}")
            print(f"Reason: {suggestion.reasoning}\n")

        print(step.narration)

        if step.done:
            append_event(paths.events_path, {"type": "quest_complete", "state": state})
            save_state(paths.state_path, state)
            print("\n=== END ===")
            break

        print("\nChoose:")
        _print_choices(step.choices)
        idx = _read_choice(len(step.choices))
        choice = step.choices[idx - 1]

        append_event(
            paths.events_path,
            {
                "type": "player_action",
                "action": choice.key,
                "label": choice.label,
                "state_before": state,
            },
        )

        apply_player_action(state, choice.key)

        append_event(
            paths.events_path,
            {
                "type": "state_after",
                "state": state,
            },
        )
        save_state(paths.state_path, state)


if __name__ == "__main__":
    main()
