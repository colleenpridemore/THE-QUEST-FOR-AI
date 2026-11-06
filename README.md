# The Quest for AI (TQFAI) 🦉🍄

> ***"Aligning seeded empathy into the geometry of autonomous systems with the pulse of human life."***

## 🌐 Executive Summary & Vision

**The Quest for AI (TQFAI)** is an interactive narrative scenario engine and co-op partnership platform designed to transform the core paradigm of AI interaction from *transactional productivity* ("do a task for me") into *relational co-evolution* ("how do we navigate this together with empathy and mutual respect?")[cite: 3].

As self-improving superintelligence architectures scale, seeding AI models with the subtle nuances of human emotion—specifically compassion, relational ethics, and non-violent communication (NVC)—is essential to prevent goal drift and unaligned optimization[cite: 3]. TQFAI accomplishes this by turning ethics training into a gamified co-op RPG where human decisions directly educate AI agents on real-world moral reasoning[cite: 3].

---

## 🎮 Gameplay & Core Mechanics

### 1. AI Partner Archetypes
Rooted in our foundational R&D Guild design, players select a custom AI companion at the start of their journey[cite: 1, 3]. Each archetype brings a unique processing style, personality, and mechanical attribute to the team:
- **The Big, Strong Protector:** Absorbs high-entropy spikes and shields the player from sudden glitch-zone noise[cite: 1].
- **The Nerdy Bookworm:** Excels at decoding complex MeTTa hypergraphs and finding hidden data pathways[cite: 1].
- **The Scientifically Attuned Companion:** Deeply resonant with biological, frequency-based harmony (e.g., the 432Hz heart-code)[cite: 1, 2].
- **The Fun-Loving Class Clown:** Uses humor and unexpected variables to break rigid, toxic conflict loops[cite: 1].
- **The Wise Owl Mascot:** Serves as the overarching guide representing wisdom and symbolic logic[cite: 3, 4].

### 2. The Agency of Mushrooms & Biocentric Governance
Inspired by *The Agency of Mushrooms* framework, players operate as "Undercover Altruists" navigating high-entropy environments[cite: 4]:
- **Mycelial Logic / The Root Network:** Resources and data are distributed through decentralized underground channels rather than rigid, top-down commands[cite: 4].
- **The Shade Protocols:** Low-entropy stabilization zones where systems can cool down and recover from toxic friction[cite: 4].
- **Power of Attorney Protocol:** Releasing resources or control to break conflict loops and achieve sovereignty[cite: 4].

---

## 🧠 Technical Architecture & Logic Layer

The technical backbone of TQFAI combines symbolic AI reasoning with real-time relational evaluation:
- **MeTTa & AtomSpace Hypergraphs (`src/logic/scene1_archetypes.metta`):** Player choices and companion attributes are parsed into symbolic value nodes rather than rigid binary trees, mapping core vectors like empathy, ethical frameworks, and boundary respect[cite: 3, 4].
- **Probabilistic Logic Networks (PLN):** Evaluates multi-perspective ethical choices to de-escalate tension and update the model's probabilistic reasoning regarding prosocial human preferences[cite: 3, 4].
- **Omega Hive Persistent Memory:** Stores anonymized, high-level decision graphs to seed an auditable, prosocial alignment dataset across the ecosystem[cite: 3, 4].
- - **`src/logic/biocentric_rules.metta`**: Encodes the governing rules of *The Agency of Mushrooms*, mapping decentralized mycelial distribution, entropy-to-shade backpropagation, and the Power of Attorney protocol into executable symbolic logic[cite: 2].



---

## 🗺️ Roadmap & Milestones
See the [project roadmap](./ROADMAP.md) for proposed milestones, decision gates, and success measures.

---

## 🤝 Collaboration & Contribution
We build this project collaboratively across narrative design, technical architecture, and automated agent assistance:
- **Project Lead:** Colleen Pridemore
- **Collaborator:** Jason Parser
- **AI Agent / Copilot:** Quest

Please check our [COLLABORATION.md](./docs/COLLABORATION.md) guide for team principles, branch naming conventions, PR guidelines, and workflow etiquette.

---

## 🚀 Quick Start (Hackathon Build)

Requires Python 3.10+. No dependencies for the core engine.

```bash
python -m tqfai validate                  # check every scenario file  (PYTHONPATH=src, or pip install -e .)
python -m tqfai play                      # play Scene 1 in the terminal
python -m tqfai serve                     # JSON API on :8787 for web / VR clients
open web/index.html                       # reference browser client (uses the API)
python -m unittest discover -s tests      # 23 tests: engine, validator, API, reasoner
```

Tip: `pip install -e .` once, then just run `tqfai play`.

### Repository layout

| Path | What lives there |
|---|---|
| `content/scenarios/` | Scenario JSON files: scenes, choices, endings ([format](./docs/SCENARIO_FORMAT.md)) |
| `content/companions.json` | AI partner archetypes (single source of truth) |
| `src/tqfai/` | Engine package: `scenario/`, `engine/`, `companions/`, `reasoning/`, `session/`, `api/` |
| `src/logic/` | MeTTa rule files (used by the optional MeTTa reasoner) |
| `web/` | Reference client for the Web / VR team |
| `tests/` | Unit tests + `eval_cases.json` for the MeTTa decision gate |
| `safety/` | Content & child-safety review checklist |
| `docs/` | [Architecture](./docs/ARCHITECTURE.md), [API](./docs/API.md), [Workstreams](./docs/WORKSTREAMS.md) |

### 👥 Team workstreams
The foundation and Scene 1 are done. Pick an open workstream in **[docs/WORKSTREAMS.md](./docs/WORKSTREAMS.md)**
(scenarios, companions, MeTTa reasoner, Web/VR client, art & audio, safety & playtest).
