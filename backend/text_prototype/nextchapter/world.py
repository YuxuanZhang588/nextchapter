from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class Choice:
    key: str
    label: str


@dataclass
class StepResult:
    narration: str
    choices: List[Choice]
    done: bool = False


def initial_world_state() -> Dict[str, Any]:
    return {
        "location": "abandoned_library",
        "quest": {
            "id": "find-the-codex",
            "stage": "arrive",
            "complete": False,
        },
        "flags": {
            "has_library_card": False,
            "found_hidden_switch": False,
            "door_unlocked": False,
            "has_codex": False,
        },
        "inventory": [],
        "relationship": {"companion_trust": 0},
    }


def apply_player_action(state: Dict[str, Any], action_key: str) -> None:
    q = state["quest"]
    flags = state["flags"]

    # High-level branching, intentionally simple for M0.
    if q["stage"] == "arrive":
        if action_key == "look":
            q["stage"] = "observe"
        elif action_key == "talk":
            q["stage"] = "librarian"
        elif action_key == "search":
            q["stage"] = "stacks"

    elif q["stage"] == "observe":
        if action_key == "inspect_desk":
            flags["has_library_card"] = True
            if "library_card" not in state["inventory"]:
                state["inventory"].append("library_card")
        elif action_key == "inspect_bookshelf":
            flags["found_hidden_switch"] = True
        elif action_key == "back":
            q["stage"] = "arrive"

    elif q["stage"] == "librarian":
        # Two routes: social route needs card; puzzle route needs hidden switch.
        if action_key == "show_card" and flags["has_library_card"]:
            flags["door_unlocked"] = True
            q["stage"] = "vault"
        elif action_key == "ask_hint":
            # Hint only, doesn't unlock by itself
            state["relationship"]["companion_trust"] += 1
        elif action_key == "back":
            q["stage"] = "arrive"

    elif q["stage"] == "stacks":
        if action_key == "pull_red_book":
            flags["found_hidden_switch"] = True
        elif action_key == "press_switch" and flags["found_hidden_switch"]:
            flags["door_unlocked"] = True
            q["stage"] = "vault"
        elif action_key == "back":
            q["stage"] = "arrive"

    elif q["stage"] == "vault":
        if action_key == "take_codex":
            flags["has_codex"] = True
            if "codex" not in state["inventory"]:
                state["inventory"].append("codex")
            q["complete"] = True
            q["stage"] = "complete"


def render_step(state: Dict[str, Any]) -> StepResult:
    q = state["quest"]
    flags = state["flags"]

    if q["stage"] == "arrive":
        narration = (
            "You arrive at the Abandoned Library. Dust hangs in the air. "
            "Your companion-agent walks beside you, quiet but alert.\n\n"
            "Objective: retrieve the sealed Codex from the library's vault."
        )
        return StepResult(
            narration=narration,
            choices=[
                Choice("look", "Look around the entrance hall"),
                Choice("talk", "Approach the masked librarian"),
                Choice("search", "Head into the stacks"),
            ],
        )

    if q["stage"] == "observe":
        narration = (
            "At the entrance hall, a cracked desk and a tall bookshelf catch your eye. "
            "A faint draft suggests a hidden passage somewhere."
        )
        choices = [
            Choice("inspect_desk", "Inspect the desk" + (" (taken)" if flags["has_library_card"] else "")),
            Choice("inspect_bookshelf", "Inspect the bookshelf" + (" (noticed)" if flags["found_hidden_switch"] else "")),
            Choice("back", "Go back"),
        ]
        return StepResult(narration=narration, choices=choices)

    if q["stage"] == "librarian":
        narration = (
            "The masked librarian tilts their head. 'Access is restricted,' they say. "
            "'Some doors open to proper credentials; others to proper curiosity.'"
        )
        choices = [
            Choice("ask_hint", "Ask for a hint"),
        ]
        if flags["has_library_card"]:
            choices.insert(0, Choice("show_card", "Show the library card"))
        choices.append(Choice("back", "Go back"))
        return StepResult(narration=narration, choices=choices)

    if q["stage"] == "stacks":
        narration = (
            "In the stacks, rows of books form a maze. One red book sits oddly pristine. "
            "A stone panel nearby looks pressable."
        )
        choices = [
            Choice("pull_red_book", "Pull the pristine red book" + (" (done)" if flags["found_hidden_switch"] else "")),
        ]
        if flags["found_hidden_switch"]:
            choices.append(Choice("press_switch", "Press the stone panel"))
        choices.append(Choice("back", "Return to the entrance hall"))
        return StepResult(narration=narration, choices=choices)

    if q["stage"] == "vault":
        narration = (
            "A hidden door grinds open, revealing a small vault. On a pedestal rests the sealed Codex."
        )
        return StepResult(
            narration=narration,
            choices=[Choice("take_codex", "Take the Codex")],
        )

    if q["stage"] == "complete":
        narration = "Quest complete. The Codex is yours. Your companion-agent watches the seal shimmer in the dark."
        return StepResult(narration=narration, choices=[], done=True)

    return StepResult(narration="(Unknown state)", choices=[Choice("back", "Go back")])
