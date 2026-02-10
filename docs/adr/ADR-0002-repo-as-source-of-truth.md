# ADR-0002: Use repo as the project source of truth

- Status: accepted
- Date: 2026-02-10

## Context
We need a durable way to track discussions, decisions, milestones, and code for a long-term AI-agent game project.

## Decision
Create a repo named `nextchapter` and store:
- Vision + milestones under `docs/`
- Decisions as ADRs under `docs/adr/`
- Discussion digests + next actions under `notes/`

## Consequences
- Project progress is auditable and reversible.
- We can later mirror milestones into GitHub Issues/Projects.
