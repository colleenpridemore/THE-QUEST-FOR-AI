# The Quest for AI (TQFAI)

**The Quest for AI is a cooperative narrative RPG and scenario simulator for people and AI companions exploring difficult choices together.** Players encounter interpersonal conflicts and ethical dilemmas, make decisions, and see how those choices affect a shared story world. The project aims to make AI interaction more empathetic and collaborative—not merely transactional.

This repository contains a playable scenario engine, companion system, deterministic reasoning interface, JSON API, terminal client, and reference browser client. The current build is a playable foundation for expanding the narrative and evaluating optional symbolic reasoning; it is not a production AI system or a persistent-memory platform.

## What the project does

- Presents authored scenarios with meaningful choices and multiple possible outcomes.
- Pairs the player with an AI companion whose dialogue supports reflection rather than grading or lecturing.
- Tracks fictional world state such as connection and tension.
- Provides a deterministic baseline reasoner, with optional MeTTa integration under development.
- Offers terminal play and a JSON API that a browser or future Web/VR client can use.

## Current status

The foundation and first scenario are playable end to end. Scenario content, companion definitions, the engine, API, tests, and CI are in place. The project roadmap and active workstreams describe the work planned next; proposed or experimental capabilities should not be read as shipped features.

## Quick start

Requires Python 3.10 or later. The core engine uses only the Python standard library.

```bash
pip install -e .
python -m tqfai validate
python -m tqfai play
python -m tqfai serve
python -m unittest discover -s tests
```

Open `web/index.html` in a browser while the API is running to try the reference browser client.

## Active workstreams

The November 29, 2026 BGI Commons HyperSprint #3 milestone is organized around five coordinated workstreams:

1. **Narrative Design & Dialogue Trees** — Draft branching dialogue, scene transitions, and non-violent communication (NVC) relational choices for Awakening Drift and upcoming scenarios.
2. **Companion Archetypes & Backstories** — Expand the companion roster with detailed backstories, personality profiles, and reflective dialogue voices for Bram, Lumi, Sora, Pogo, and Hoot.
3. **MeTTa Symbolic Reasoning & Biocentric Rules** — Develop and evaluate OpenCog Hyperon MeTTa predicates, archetype transitions, and non-coercive relational logic alongside the baseline reasoner.
4. **Web/VR Client & Empathy Check-In UI** — Design and prototype empathy check-ins, companion responses, and world-state feedback for the browser client and a future Web/VR bridge.
5. **Playtesting & Scenario Validation** — Run terminal and browser playtests for initial scene flows, verify ending reachability, and check alignment with relational safety rules.

See [Team Workstreams](./docs/WORKSTREAMS.md) for scope, key paths, governance, and collaboration details.

All workstreams follow the [Collaboration Guide](./docs/COLLABORATION.md). Please coordinate in the BioCentric Autonomy Lab (BAL) channel and confirm scope with the Project Lead before opening a PR.

## Repository map

| Path | Purpose |
|---|---|
| `content/scenarios/` | Scenario data: scenes, choices, and endings ([format](./docs/SCENARIO_FORMAT.md)). |
| `content/companions.json` | Companion archetypes and configuration. |
| `src/tqfai/` | Engine, scenario loader and validator, companions, reasoning, sessions, CLI, and API. |
| `src/logic/` | Optional MeTTa rule files for symbolic reasoning. |
| `src/engine/metta_connector.py` | Legacy MeTTa exploration connector, retained for reference. |
| `web/` | Reference browser client. |
| `tests/` | Unit tests and reasoning evaluation cases. |
| `safety/` | Content and child-safety review materials. |
| `docs/` | [Architecture](./docs/ARCHITECTURE.md), [API](./docs/API.md), [roadmap](./ROADMAP.md), [workstreams](./docs/WORKSTREAMS.md), and [collaboration](./docs/COLLABORATION.md). |

## Technical approach

The engine loads scenarios and companion data, then uses a transparent baseline reasoner by default. MeTTa is an optional research area and should only be adopted when evaluation shows it improves on the baseline. Sessions are currently in-memory: they use random IDs and contain no names, ages, or free text. Persistent memory is explicitly outside scope until the project passes its review gates.

See [Architecture](./docs/ARCHITECTURE.md) for design details.

## Team and collaboration

- **Project Lead:** Colleen Pridemore
- **Advisor:** Khellar Crawford — sNET Senior Developer
- **Task Coordination:** Check the BAL Telegram group or open an issue referencing the relevant workstream before starting a new branch.

We welcome contributions to scenario writing, companion dialogue, reasoning, the browser client, visual design, and safety review. Please read the [Team Workstreams](./docs/WORKSTREAMS.md) and [Collaboration Guide](./docs/COLLABORATION.md) before contributing.

## Project documents

- [Roadmap](./ROADMAP.md)
- [Architecture](./docs/ARCHITECTURE.md)
- [API reference](./docs/API.md)
- [Scenario format](./docs/SCENARIO_FORMAT.md)
- [Team workstreams](./docs/WORKSTREAMS.md)
- [Collaboration guide](./docs/COLLABORATION.md)
