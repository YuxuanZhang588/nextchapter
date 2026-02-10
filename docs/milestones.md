# Milestones

## M0 — Vertical Slice (prove the concept)
Goal: a minimal playable slice proving “player + AI agents co-explore” works.

Deliverables (draft):
- One small area / scene
- One agent-character with a clear role
- One quest/task chain with at least 2 viable solutions
- A simple gacha pull that grants the agent-character
- Basic world state persistence (even if file-based)
- Instrumentation: log agent decisions + player actions for replay/debug

Acceptance:
- A player can complete the task with agent collaboration
- The experience differs meaningfully from a scripted NPC

## M1 — Character tiers + cost loop
- Define tier system (R/SR/SSR) as capability boundaries (not just flavor)
- Implement per-tier budgets (memory, tool access, planning depth)
- Basic economy: pulls, upgrades, daily loop (placeholder)

## M2 — Multi-agent collaboration
- 2–3 agents can coordinate (plan -> act -> reflect)
- Conflict resolution / arbitration rules
- World events affected by agent actions, with replay
