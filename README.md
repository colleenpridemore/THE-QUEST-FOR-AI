# The Quest for AI (TQFAI)

**The Quest for AI is a cooperative narrative RPG and scenario simulator for people and AI companions exploring difficult choices together.** Players encounter interpersonal conflicts and ethical dilemmas, choose how to respond, and watch the story adapt to their decisions. Scene and companion content is data-driven, while a symbolic reasoning layer and deterministic fallback evaluate those choices.

This repository provides a playable scenario engine, companion system, OpenCog Hyperon MeTTa symbolic reasoning layer, JSON API, terminal client, and reference browser client. The deterministic Python fallback keeps the project usable when Hyperon is unavailable.

## What the project does

- Presents authored scenarios with meaningful choices and multiple possible outcomes.
- Pairs the player with an AI companion whose dialogue supports reflection rather than grading or lecturing.
- Tracks fictional world state such as connection and tension.
- Uses OpenCog Hyperon MeTTa rule sets as its core symbolic reasoning layer, with deterministic baseline behavior available when Hyperon is unavailable or explicitly selected.
- Offers terminal play and a JSON API that a browser or future Web/VR client can use.

## Current status

The foundation and first scenario are playable end to end. Scenario content, companion definitions, the engine, API, tests, and CI are in place. The project roadmap and active workstreams describe the next phases for scenario depth, reasoning, browser/VR presentation, and playtesting.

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
3. **MeTTa Symbolic Reasoning & Biocentric Rules** — Develop and evaluate OpenCog Hyperon MeTTa predicates, archetype transitions, and non-coercive relational logic alongside the baseline benchmarks.
4. **Web/VR Client & Empathy Check-In UI** — Design and prototype empathy check-ins, companion responses, and world-state feedback for the browser client and a future Web/VR bridge.
5. **Playtesting & Scenario Validation** — Run terminal and browser playtests for initial scene flows, verify ending reachability, and check alignment with relational safety rules.

See [Team Workstreams](./docs/WORKSTREAMS.md) for scope, key paths, governance, and collaboration details. Coordinate in the BioCentric Autonomy Lab (BAL) channel and confirm scope with the Project Lead before starting a new branch.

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

## Architectural Context & Companion Repositories

**The Quest for AI (TQFAI)** serves as the application-layer relational intelligence engine and MeTTa/PLN reference implementation within the **Bio-Cybernetic Autonomy (BAL)** ecosystem. To keep this repository focused on playable systems and active validation, the supporting tenets, governance boundaries, and staging evidence live in companion repositories and reference documents:

* **Domain Ontology & Semantic Anchors (`BAL-Lexicon`):**  
  The relational tenets, biocentric definitions, and semantic weights used to seed multi-agent staging runs (including the **XEON** and **Argon** validation tests on OmegaHive) are maintained in [colleenpridemore/BAL-Lexicon](https://github.com/colleenpridemore/BAL-Lexicon).
* **Boundary & Refusal Governance (`Threshold Guardian Protocol — TGP v1.3`):**  
  TQFAI’s application-level boundary checks—specifically non-extractive refusal logic (*The Sovereignty Clause*) and time-bounded observation prior to committing relational state changes (*Pre-Threshold Protocol*)—are implemented in the engine and documented for design review.
* **Multi-Agent Runtime Validation (`OmegaHive`):**  
  This repository packages the local symbolic reasoning stack (`MettaReasoner`, `RulesBaseline`, and NVC/empathy inference rules) alongside empirical staging validation artifacts demonstrating how the local and companion-stack governance layers operate together.

## Companion Relational Ontology & Staging Validation

*The Quest for AI* pairs its cooperative narrative RPG engine and Scene 1 (*Squad Night in Sporelands* / `s01_the_lagging_teammate`) with a modular, formally verified relational ontology and empirical multi-agent validation suite:

* **Canonical Ontology & MeTTa Logic ([`colleenpridemore/BAL-Lexicon`](https://github.com/colleenpridemore/BAL-Lexicon)):** Defines the core Bio-Cybernetic Autonomy (BAL) vocabulary, symbolic notation (`((◯◌◯)[↻])` / `((RI=RelationalIntelligence)[RSI=RecursiveSelfImprovement])`), and executable OpenCog Hyperon MeTTa rules (`src/logic/harmonic_resonance.metta`) encoding the **Theorem of Harmonic Resonance (HRT)**—verified via automated `pytest` assertions (`tests/test_harmonic_resonance.py`).
* **OmegaHive Staging Validation (`docs/STAGING_VALIDATION.md`):** Documents the November 26–29, 2026 controlled two-mind smoke test on OmegaHive Staging (`XEON` as Conductor/Explorer paired with `Argon` as Steward/Critic), demonstrating how decoupled `LEXICON_CORE` tenets anchor multi-agent reasoning, security boundary audits, and token discipline within ephemeral staging constraints.

## Technical approach

TQFAI's core symbolic reasoning design uses OpenCog Hyperon MeTTa. When Hyperon is available, the automatic reasoner creates a MeTTa runner and loads every `.metta` rule file in `src/logic/`, including the scenario evaluation and companion archetype rules.

The current adapter initializes the symbolic layer and loads its rules, while its companion interpretation query is still a scaffold and currently returns baseline-backed interpretation content. See [ARCHITECTURE.md](./docs/ARCHITECTURE.md) for the system boundaries and data flow.

## Team and collaboration

- **Project Lead:** Colleen Pridemore
- **Advisor:** Khellar Crawford — sNET Senior Developer
- **Collaborators:** James Parser, David Ring
- **Task Coordination:** Check the BAL Telegram group or open an issue referencing the relevant workstream before starting a new branch.

We welcome contributions to scenario writing, companion dialogue, symbolic reasoning, the browser client, visual design, and safety review. Please read the [Team Workstreams](./docs/WORKSTREAMS.md) and [Collaboration Guide](./docs/COLLABORATION.md) before proposing changes.

## Project documents

- [Roadmap](./ROADMAP.md)
- [Architecture](./docs/ARCHITECTURE.md)
- [API reference](./docs/API.md)
- [Scenario format](./docs/SCENARIO_FORMAT.md)
- [Team workstreams](./docs/WORKSTREAMS.md)
- [Collaboration guide](./docs/COLLABORATION.md)
- [Release notes](./docs/RELEASE_NOTES.md)
- [IONATION® / AtomSpace architectural milestone](./docs/IONATION_ATOMSPACE_ARCHITECTURAL_MILESTONE.md)
- [PLN deduction rule walkthrough](./docs/PLN%20Deduction%20Rule%20Walkthrough%20-%20TQFAI%20%26%20BioCentric%20Autonomy%20Lab.md)
