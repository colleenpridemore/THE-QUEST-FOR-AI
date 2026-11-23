1| # The Quest for AI (TQFAI)
2| 
3| **The Quest for AI is a cooperative narrative RPG and scenario simulator for people and AI companions exploring difficult choices together.** Players encounter interpersonal conflicts and ethical dilemmas, with the goal of cultivating compassion, perspective-taking, and relational awareness.
4| 
5| This repository provides a playable scenario engine, companion system, OpenCog Hyperon MeTTa symbolic reasoning layer, JSON API, terminal client, and reference browser client. The deterministic Python baseline preserves end-to-end play when Hyperon is unavailable.
6| 
7| ## What the project does
8| 
9| - Presents authored scenarios with meaningful choices and multiple possible outcomes.
10| - Pairs the player with an AI companion whose dialogue supports reflection rather than grading or lecturing.
11| - Tracks fictional world state such as connection and tension.
12| - Uses OpenCog Hyperon MeTTa rule sets as its core symbolic reasoning layer, with deterministic baseline behavior available when Hyperon is unavailable or explicitly selected.
13| - Offers terminal play and a JSON API that a browser or future Web/VR client can use.
14| 
15| ## Current status
16| 
17| The foundation and first scenario are playable end to end. Scenario content, companion definitions, the engine, API, tests, and CI are in place. The project roadmap and active workstreams describe the next development phases.
18| 
19| ## Quick start
20| 
21| Requires Python 3.10 or later. The core engine and deterministic fallback use the Python standard library. Install the optional Hyperon runtime to activate the MeTTa reasoning layer automatically:
22| 
23| ```bash
24| pip install -e ".[metta]"
25| python -m tqfai validate
26| python -m tqfai play
27| python -m tqfai serve
28| python -m unittest discover -s tests
29| ```
30| 
31| Without the `metta` extra, play and serve automatically use `RulesBaseline`. To explicitly select the deterministic fallback even when Hyperon is installed, pass `--reasoner baseline` to `play` or `serve`:
32| 
33| ```bash
34| python -m tqfai play --reasoner baseline
35| python -m tqfai serve --reasoner baseline
36| ```
37| 
38| Open `web/index.html` to try the reference browser client while the API is running.
39| 
40| ## Active workstreams
41| 
42| The November 29, 2026 BGI Commons HyperSprint #3 milestone is organized around five coordinated workstreams:
43| 
44| 1. **Narrative Design & Dialogue Trees** — Draft branching dialogue, scene transitions, and non-violent communication (NVC) relational choices for Awakening Drift and upcoming scenarios.
45| 2. **Companion Archetypes & Backstories** — Expand the companion roster with detailed backstories, personality profiles, and reflective dialogue voices for Bram, Lumi, Sora, Pogo, and Hoot.
46| 3. **MeTTa Symbolic Reasoning & Biocentric Rules** — Develop and evaluate OpenCog Hyperon MeTTa predicates, archetype transitions, and non-coercive relational logic alongside the baseline benchmarks.
47| 4. **Web/VR Client & Empathy Check-In UI** — Design and prototype empathy check-ins, companion responses, and world-state feedback for the browser client and a future Web/VR bridge.
48| 5. **Playtesting & Scenario Validation** — Run terminal and browser playtests for initial scene flows, verify ending reachability, and check alignment with relational safety rules.
49| 
50| See [Team Workstreams](./docs/WORKSTREAMS.md) for scope, key paths, governance, and collaboration details. Coordinate in the BioCentric Autonomy Lab (BAL) channel and confirm scope with the Project Lead before beginning a major change.
51| 
52| ## Repository map
53| 
54| | Path | Purpose |
55| | --- | --- |
56| | `content/scenarios/` | Scenario data: scenes, choices, and endings ([format](./docs/SCENARIO_FORMAT.md)). |
57| | `content/companions.json` | Companion archetypes and configuration. |
58| | `src/tqfai/` | Engine, scenario loader and validator, companions, reasoning, sessions, CLI, and API. |
59| | `src/logic/biocentric_rules.metta` | Biocentric scenario evaluation and governance rules. |
60| | `src/logic/scene1_archetypes.metta` | Scene 1 archetypes, vulnerability states, and response rules. |
61| | `src/engine/metta_connector.py` | Legacy MeTTa exploration connector, retained for reference. |
62| | `web/` | Reference browser client. |
63| | `tests/` | Unit tests and reasoning evaluation cases. |
64| | `safety/` | Content and child-safety review materials. |
65| | `docs/` | [Architecture](./docs/ARCHITECTURE.md), [API](./docs/API.md), [roadmap](./ROADMAP.md), [workstreams](./docs/WORKSTREAMS.md), and [collaboration](./docs/COLLABORATION.md). |
66| 
67| ## Technical approach
68| 
69| TQFAI's core symbolic reasoning design uses OpenCog Hyperon MeTTa. When Hyperon is available, the automatic reasoner creates a MeTTa runner and loads every `.metta` rule file in `src/logic/`, including the biocentric, archetype, and empathy rules.
70| 
71| The current adapter initializes the symbolic layer and loads its rules, while its companion interpretation query is still a scaffold and currently returns baseline-backed interpretation content. See [the architecture document](./docs/ARCHITECTURE.md) for component boundaries and [the PLN deduction rule walkthrough](./docs/PLN%20Deduction%20Rule%20Walkthrough%20-%20TQFAI%20%26%20BioCentric%20Autonomy%20Lab.md) for a line-by-line explanation of chaining truth values in MeTTa.
72| 
73| ## Team and collaboration
74| 
74| 
75| - **Project Lead:** Colleen Pridemore
76| - **Advisor:** Khellar Crawford — sNET Senior Developer
77| - **Collaborators:** James Parser, David Ring
78| - **Task Coordination:** Check the BAL Telegram group or open an issue referencing the relevant workstream before starting a new branch.
79| 
80| We welcome contributions to scenario writing, companion dialogue, symbolic reasoning, the browser client, visual design, and safety review. Please read the [Team Workstreams](./docs/WORKSTREAMS.md) and [Collaboration Guide](./docs/COLLABORATION.md) before proposing substantial changes.
81| 
82| ## Project documents
83| 
84| - [Roadmap](./ROADMAP.md)
85| - [Architecture](./docs/ARCHITECTURE.md)
86| - [API reference](./docs/API.md)
87| - [Scenario format](./docs/SCENARIO_FORMAT.md)
88| - [Team workstreams](./docs/WORKSTREAMS.md)
89| - [Collaboration guide](./docs/COLLABORATION.md)
90| 