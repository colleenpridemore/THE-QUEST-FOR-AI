# The Quest for AI (TQFAI)

**The Quest for AI is a cooperative narrative RPG and scenario simulator for people and AI companions exploring difficult choices together.** Players encounter interpersonal conflicts and ethical dilemmas, make decisions, and see how those choices affect a shared story world. Built in the BioCentric Autonomy Lab / SingularityNET ecosystem, TQFAI centers relational autonomy, biocentric governance, and collaborative reasoning.

This repository provides a playable scenario engine, companion system, OpenCog Hyperon MeTTa symbolic reasoning layer, JSON API, terminal client, and reference browser client. The deterministic Python reasoner is the stdlib fallback and benchmark reference—not the project's primary reasoning design.

## What the project does

- Presents authored scenarios with meaningful choices and multiple possible outcomes.
- Pairs the player with an AI companion whose dialogue supports reflection rather than grading or lecturing.
- Tracks fictional world state such as connection and tension.
- Uses OpenCog Hyperon MeTTa rule sets as its core symbolic reasoning layer, with deterministic baseline behavior available when Hyperon is unavailable or explicitly selected.
- Offers terminal play and a JSON API that a browser or future Web/VR client can use.

## Current status

The foundation and first scenario are playable end to end. Scenario content, companion definitions, the engine, API, tests, and CI are in place. The project roadmap and active workstreams describe the work planned next; proposed or experimental capabilities should not be read as shipped features. The MeTTa adapter loads all `.metta` rule sets under `src/logic/` when Hyperon is installed; its companion interpretation query bridge remains under development, so current interpretation output is baseline-backed.

## Quick start

Requires Python 3.10 or later. The core engine and deterministic fallback use the Python standard library. Install the optional Hyperon runtime to activate the MeTTa reasoning layer automatically:

```bash
pip install -e ".[metta]"
python -m tqfai validate
python -m tqfai play
python -m tqfai serve
python -m unittest discover -s tests
```

Without the `metta` extra, play and serve automatically use `RulesBaseline`. To explicitly select the deterministic fallback even when Hyperon is installed, pass `--reasoner baseline` to `play` or `serve`:

```bash
python -m tqfai play --reasoner baseline
python -m tqfai serve --reasoner baseline
```

Open `web/index.html` to try the reference browser client while the API is running.

## Active workstreams

The November 29, 2026 BGI Commons HyperSprint #3 milestone is organized around five coordinated workstreams:

1. **Narrative Design & Dialogue Trees** — Draft branching dialogue, scene transitions, and non-violent communication (NVC) relational choices for Awakening Drift and upcoming scenarios.
2. **Companion Archetypes & Backstories** — Expand the companion roster with detailed backstories, personality profiles, and reflective dialogue voices for Bram, Lumi, Sora, Pogo, and Hoot.
3. **MeTTa Symbolic Reasoning & Biocentric Rules** — Develop and evaluate OpenCog Hyperon MeTTa predicates, archetype transitions, and non-coercive relational logic alongside the baseline benchmark.
4. **Web/VR Client & Empathy Check-In UI** — Design and prototype empathy check-ins, companion responses, and world-state feedback for the browser client and a future Web/VR bridge.
5. **Playtesting & Scenario Validation** — Run terminal and browser playtests for initial scene flows, verify ending reachability, and check alignment with relational safety rules.

See [Team Workstreams](./docs/WORKSTREAMS.md) for scope, key paths, governance, and collaboration details. Coordinate in the BioCentric Autonomy Lab (BAL) channel and confirm scope with the Project Lead before opening a PR.

## Repository map

| Path | Purpose |
| --- | --- |
| `content/scenarios/` | Scenario data: scenes, choices, and endings ([format](./docs/SCENARIO_FORMAT.md)). |
| `content/companions.json` | Companion archetypes and configuration. |
| `src/tqfai/` | Engine, scenario loader and validator, companions, reasoning, sessions, CLI, and API. |
| `src/logic/biocentric_rules.metta` | Biocentric scenario evaluation and governance rules. |
| `src/logic/scene1_archetypes.metta` | Scene 1 archetypes, vulnerability states, and response rules. |
| `src/engine/metta_connector.py` | Legacy MeTTa exploration connector, retained for reference. |
| `web/` | Reference browser client. |
| `tests/` | Unit tests and reasoning evaluation cases. |
| `safety/` | Content and child-safety review materials. |
| `docs/` | [Architecture](./docs/ARCHITECTURE.md), [API](./docs/API.md), [roadmap](./ROADMAP.md), [workstreams](./docs/WORKSTREAMS.md), and [collaboration](./docs/COLLABORATION.md). |

## Technical approach

TQFAI's core symbolic reasoning design uses OpenCog Hyperon MeTTa. When Hyperon is available, the automatic reasoner creates a MeTTa runner and loads every `.metta` rule file in `src/logic/`, including `biocentric_rules.metta` and `scene1_archetypes.metta`. `RulesBaseline` is the transparent deterministic stdlib fallback when Hyperon is not installed, and a benchmark reference for evaluation and dependency-free CI/terminal testing. Select it explicitly with `--reasoner baseline` when desired.

The current adapter initializes the symbolic layer and loads its rules, while its companion interpretation query is still a scaffold and currently returns baseline-backed interpretation content. Sessions are in-memory; persistent memory is outside scope until it passes the project's review gates. See [Architecture](./docs/ARCHITECTURE.md) for details.

## Team and collaboration

- **Project Lead:** Colleen Pridemore
- **Advisor:** Khellar Crawford — sNET Senior Developer
- **Task Coordination:** Check the BAL Telegram group or open an issue referencing the relevant workstream before starting a new branch.

We welcome contributions to scenario writing, companion dialogue, symbolic reasoning, the browser client, visual design, and safety review. Please read the [Team Workstreams](./docs/WORKSTREAMS.md) and [Collaboration Guide](./docs/COLLABORATION.md) before contributing.

## Project documents

- [Roadmap](./ROADMAP.md)
- [Architecture](./docs/ARCHITECTURE.md)
- [API reference](./docs/API.md)
- [Scenario format](./docs/SCENARIO_FORMAT.md)
- [Team workstreams](./docs/WORKSTREAMS.md)
- [Collaboration guide](./docs/COLLABORATION.md)
