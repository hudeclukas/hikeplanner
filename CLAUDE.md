# Plan My Hike! — working agreement

Multi-day hiking trip planner: finds routes that satisfy per-day limits (time, distance,
ascent/descent) and puts overnight stays, water and food along the way. City sightseeing
trips come later. Product vision: `README.md`.

## Process: phase gates (mandatory)

The project follows phases. **Do not start a phase until the user has explicitly accepted
the previous one.** "Accepted" means the user said so in conversation; record it in the
table below (date + what was accepted).

| # | Phase | Output | Status |
|---|-------|--------|--------|
| 1 | Requirements analysis | `docs/requirements/` (FR/NFR, glossary, open questions) + `docs/research/` | **in progress** |
| 2 | Architecture & algorithm design | `docs/architecture/` (C4 diagrams, ADRs), `docs/algorithm/` | not started |
| 3 | Implementation plan | ordered backlog traced to FR/NFR IDs | not started |
| 4 | Implementation & verification | code + tests | not started |

Rules:
- Until phase 4 is accepted to start, **do not change product code** in `api/`, `web/`,
  `worker/`, `infra/`. Only `docs/`, `CLAUDE.md`, and `.claude/` change.
  Throwaway experiments go in the scratchpad, not the repo.
- The code currently in the repo is a **first-generation prototype**. It is not a baseline:
  requirements and design must not be bent to fit it. Phase 3 decides what is kept.
- When a decision is made, write it down (requirement, ADR, or stakeholder input) in the same
  change. Undocumented decisions don't exist.
- Open questions go to `docs/requirements/open-questions.md`; don't silently assume.

## Documentation layout and conventions

- `docs/requirements/stakeholder-input.md`: the user's answers and decisions, verbatim-ish, dated. Source of truth for intent.
- `docs/requirements/requirements.md`: functional `FR-<AREA>-<NN>` and non-functional `NFR-<CAT>-<NN>`.
  Each has: statement, rationale, acceptance criteria (testable), priority (MoSCoW), source.
  Areas: `ROUTE`, `DAY`, `POI`, `STAY`, `SUPPLY`, `MAP`, `UI`, `I18N`, `DATA`. NFR categories: `PERF`, `SCAL`, `AVAIL`, `SEC`, `PRIV`, `I18N`, `MAINT`, `PORT`, `COST`, `LEGAL`, `A11Y`.
  IDs are never reused or renumbered; deprecated ones are marked, not deleted.
- `docs/requirements/glossary.md`: domain terms (leg, stage, overnight node, POI, round trip…).
- `docs/requirements/open-questions.md`: `Q-NN`, with owner and status.
- `docs/research/`: data-source findings (`<source>-<topic>.md`), each claim with a link and access date.
- `docs/architecture/`: C4 diagrams in Mermaid (`c4-context.md`, `c4-container.md`, `c4-component-*.md`),
  sequence diagrams, and `adr/NNNN-title.md` (Context / Decision / Alternatives / Consequences / Related requirements).
- `docs/algorithm/`: formal problem definition, chosen approach, complexity, pseudo-code.
- `docs/test-strategy/`: test plan and requirement → test traceability.
- Diagrams are Mermaid inside Markdown so they render on GitHub and diff in review.
- Docs are written in English.

## Subagents (`.claude/agents/`)

| Agent | Phase | Use for |
|-------|-------|---------|
| `requirements-analyst` | 1 | Turning input into FR/NFR, glossary, open questions |
| `geo-data-researcher` | 1–2 | What Mapy.com / OSM / others can actually provide; limits, licences |
| `architect` | 2 | C4 diagrams, ADRs, provider abstraction, job model |
| `route-algorithm-designer` | 2 | Formal planning problem, algorithm choice, scoring |
| `test-engineer` | 3–4 | Test strategy, traceability, tests |

Spawn an agent only for work that fits its description; the main session does integration and talks to the user.

## Key decisions so far
See `docs/requirements/stakeholder-input.md`. Highlights:
- Overnight stays can be anywhere; the user picks the accepted stay types from a list.
- Long-term: public app usable by anyone. Start region: Slovakia + Czechia. UI localized, with English from day one (whether Slovak/Czech are also needed at launch: Q-05).
- Planning may take several seconds, up to ~30 s for complex trips, with a progress indicator.
- City sightseeing comes later; planning algorithms must be generic enough to support it with minor changes.

## Tech stack (proposed in README, to be confirmed by ADRs in phase 2)
Next.js + React + TypeScript; FastAPI; Python planning engine (networkx, Shapely, OR-Tools if justified);
PostgreSQL + PostGIS; Redis + RQ/Dramatiq; Mapy.com behind a provider abstraction; Docker Compose locally.

## Commands (prototype; valid once phase 4 starts)
- `make up` / `make down`: run the stack with Docker Compose
- `make api-test`: backend tests (`cd api && uv run pytest tests/ -v`)
- `make web-build`: frontend build

## Git
- Commit messages: imperative mood, prefixed by area: `docs(req): …`, `docs(arch): …`, `api: …`, `web: …`.
- Never commit secrets (`.env`, API keys). Mapy API key lives only in `.env`.
