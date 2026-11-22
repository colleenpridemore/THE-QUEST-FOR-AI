# Team Workstreams (BGI Commons HyperSprint #3)

This document outlines active collaboration tracks for **The Quest for AI (TQFAI)** ahead of the **November 29, 2026** BGI Commons HyperSprint #3 milestone. 

All workstreams follow our [Collaboration Guide](./COLLABORATION.md): please coordinate in the BioCentric Autonomy Lab (BAL) channel and confirm scope with the Project Lead before opening a PR so efforts stay aligned and non-overlapping.

---

## Active Contribution Tracks

### 1. Narrative Design & Dialogue Trees
* **Focus:** Drafting branching dialogue trees, scene transitions, and Non-Violent Communication (NVC) relational choices for Scene 1 (*Awakening Drift*) and upcoming scenarios.
* **Key Paths:** `content/scenarios/`, `docs/SCENARIO_FORMAT.md`

### 2. Companion Archetypes & Backstories
* **Focus:** Fleshing out detailed backstories, personality profiles, and reflective (non-preachy) dialogue voices for our companion roster (**Bram, Lumi, Sora, Pogo, and Hoot**).
* **Key Paths:** `content/companions.json`, `src/tqfai/companions/`

### 3. MeTTa Symbolic Reasoning & Biocentric Rules
* **Focus:** Developing and evaluating OpenCog Hyperon **MeTTa** predicates, archetype transitions, and non-coercive relational logic alongside the baseline reasoner.
* **Key Paths:** `src/logic/biocentric_rules.metta`, `src/logic/scene1_archetypes.metta`, `src/tqfai/reasoning/`

### 4. Web/VR Client & Empathy Check-In UI
* **Focus:** Designing UI mockups and interactive flows for empathy check-ins, companion responses, and world-state feedback in the browser client (and future Web/VR bridge).
* **Key Paths:** `web/`, `src/tqfai/api/`

### 5. Playtesting & Scenario Validation
* **Focus:** Running end-to-end terminal and browser playtests of initial scene flows, verifying ending reachability, and checking alignment with relational safety checklists.
* **Key Paths:** `tests/`, `safety/`

---

## Governance & Attribution
* **Project Lead:** Colleen Pridemore (BioCentric Autonomy Lab)
* **Advisor:** Khellar Crawford — sNET Senior Developer
* **Task Coordination:** Please check in via the BAL Telegram group or open an issue referencing the track above before starting work on a new branch.
