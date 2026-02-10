from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class AgentSuggestion:
    title: str
    reasoning: str
    proposed_actions: List[str]


class CompanionAgent:
    """M0 companion agent (rule-based).

    This is intentionally deterministic/offline for the first vertical slice.
    Later we can swap this with an LLM-backed policy while keeping the interface.
    """

    name: str = "Aster"

    def suggest(self, state: Dict[str, Any]) -> AgentSuggestion:
        q = state["quest"]
        flags = state["flags"]

        if q["stage"] == "arrive":
            return AgentSuggestion(
                title="Split search: credentials vs mechanism",
                reasoning=(
                    "We need vault access. There are usually two paths: get a credential, "
                    "or discover a hidden mechanism."
                ),
                proposed_actions=["look", "talk", "search"],
            )

        if q["stage"] == "observe":
            if not flags["has_library_card"]:
                return AgentSuggestion(
                    title="Check the desk for credentials",
                    reasoning="A library card could persuade the librarian or open something locked.",
                    proposed_actions=["inspect_desk"],
                )
            if not flags["found_hidden_switch"]:
                return AgentSuggestion(
                    title="Inspect the bookshelf for a hidden trigger",
                    reasoning="Hidden doors often have visual tells near shelves or frames.",
                    proposed_actions=["inspect_bookshelf"],
                )

        if q["stage"] == "librarian":
            if flags["has_library_card"]:
                return AgentSuggestion(
                    title="Use the card",
                    reasoning="We have a credential; try presenting it.",
                    proposed_actions=["show_card"],
                )
            return AgentSuggestion(
                title="Get a hint, but don't get stuck",
                reasoning="We can ask for a clue, but also search the room for alternate access.",
                proposed_actions=["ask_hint", "back"],
            )

        if q["stage"] == "stacks":
            if not flags["found_hidden_switch"]:
                return AgentSuggestion(
                    title="Interact with the odd red book",
                    reasoning="The pristine book stands out—likely a trigger.",
                    proposed_actions=["pull_red_book"],
                )
            return AgentSuggestion(
                title="Press the panel",
                reasoning="We found the trigger; activate the mechanism.",
                proposed_actions=["press_switch"],
            )

        if q["stage"] == "vault":
            return AgentSuggestion(
                title="Secure the objective",
                reasoning="Take the Codex and leave before anything changes.",
                proposed_actions=["take_codex"],
            )

        return AgentSuggestion(
            title="No suggestion",
            reasoning="",
            proposed_actions=[],
        )
