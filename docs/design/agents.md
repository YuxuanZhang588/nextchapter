# Agent Characters (draft)

## Definition
A character is an AI agent with:
- A role (combat/support/social/questing/etc.)
- A bounded action space (what it can do)
- A memory budget (what it can remember)
- A tool budget (what APIs/tools it can call)
- A cost profile (model + token + frequency)

## Design goals
- Fun, legible behavior (player understands why it acts)
- Bounded freedom (no runaway actions)
- Tiering maps to capabilities in a measurable way
