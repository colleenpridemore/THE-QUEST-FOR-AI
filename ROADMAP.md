# The Quest for AI: Product Roadmap

This roadmap turns the [project ideation](./🎮%20Project%20Submission_%20_The%20Quest%20for%20AI_%20(TQFAI).md) into a sequence of testable product milestones. It prioritizes a small, safe, playable prototype over claims about general intelligence, sentience, or alignment.

## Product direction

Build a family-friendly, cooperative narrative experience in which a player and an AI companion explore an ethical dilemma, explain their perspectives, and choose a resolution together. The Owl companion guides reflection without judging the player.

The initial product is an educational narrative prototype, not a way to train or align a general-purpose AI model. Player choices can inform the experience only with clear consent and safeguards; the core experience must not require personal or sensitive data.

## Milestones

### 0. Define the experience and safety boundaries

**Deliverables**

- A concise product brief covering audience, learning goals, platforms, accessibility needs, and what the prototype will not do.
- A documented choice model for empathy, ethical perspective, and boundary respect. These are prompts for reflection, not objective scores of a person.
- A privacy and safety plan covering age-appropriate content, consent, data collection, retention, deletion, and adult oversight where appropriate.
- Scenario concepts and a review checklist for harm, bias, and clarity.

**Exit criteria**

- Intended users and learning outcomes can be described and tested.
- Scenario content and data-handling boundaries have been reviewed before user testing.
- No personal or sensitive player data is required for the core experience.

### 1. Prototype one complete scenario

**Deliverables**

- A playable, single-session scenario based on a familiar, low-stakes misunderstanding.
- A simple interface for reading the scene, considering perspectives, and making a choice.
- A scripted AI companion that asks clarifying questions, acknowledges uncertainty, and supports player agency.
- A branching outcome with a non-punitive path to revisit or reflect.
- A visual direction inspired by the bioluminescent palette and Owl guide in the ideation.
- [ ] Author and validate the remaining UI/playtest work; the `s01_the_lagging_teammate` scenario is already authored and wired to `ionation_empathy_bridge.metta`, with 23 automated tests passing.

**Milestone 1 status:** The first scenario is not starting from zero. Its remaining work is focused on UI/client-server connectivity and representative playtesting rather than scenario creation or core symbolic bridge integration.

**Exit criteria**

- A player can complete the scenario from introduction through resolution without developer assistance.
- The scenario has meaningful choices and at least two distinct outcomes.
- Usability sessions show that players understand the choices and feel free to disagree with the companion.

### 2. Establish the narrative engine and authoring workflow

**Deliverables**

- A reusable, versioned scenario format for scenes, choices, character reactions, and endings.
- A deterministic narrative engine that loads scenarios and produces repeatable outcomes.
- At least three reviewed scenarios spanning interpersonal boundaries, workplace misunderstanding, and shared-resource allocation.
- Automated checks for malformed scenario content and unreachable branches.

#### Event hooks and architecture mapping

- [x] Prototype an event-driven hook registry for narrative events and archetype changes.
- [ ] Connect narrative event context to actual MeTTa/AtomSpace evaluation. Structural file checks are not a MeTTa parser or runtime evaluation.
- [ ] Make hook and MeTTa-check failures fail the test command.
- [ ] Test event dispatch, fact translation, rule evaluation, and response selection independently.

The event prototype is a starting point for an event-to-reasoning pipeline, not a sentient-agent implementation. Event context should be validated and normalized, represented as transient MeTTa facts or relations, and kept separate from persistent player data. Responses and their reasons should remain explainable and player-respecting.

#### IONATION® and PLN symbolic bridge

- [x] Document the IONATION®-inspired frequency-to-qualia-to-NVC-needs mapping in MeTTa.
- [x] Represent empathy-priority estimates with strength and confidence values and document PLN deduction/revision concepts.
- [x] Connect the bridge to the biocentric rule layer as an inspectable symbolic architecture milestone.
- [ ] Validate Hyperon loading, mapping behavior, truth-value bounds, deduction edge cases, and safety guards with automated tests.
- [ ] Compare symbolic outputs with the deterministic baseline on fixed scenarios.
- [ ] Connect user-facing interpretation queries to symbolic rules; until then, preserve the baseline-backed fallback.

The IONATION® and PLN work is currently a documented symbolic-rule integration. It does not imply sentience, human equivalence, moral authority, clinical interpretation, or definitive judgments about a player.

#### DAS context broker prototype

- [x] Add `src/tqfai/context_broker.py` with a `ContextBroker` interface and a phase-one in-memory `LocalMeTTaContextBroker`.
- [ ] Define and test the DAS/AtomSpace serialization and adapter boundary.
- [ ] Integrate scoped narrative-event and session context with the broker without changing the deterministic baseline.
- [ ] Add read/write tests covering relation insertion, scoped context retrieval, malformed input, and unavailable Hyperon/DAS services.
- [ ] Document identifier separation, transient-session defaults, retention, access controls, and privacy guarantees.
- [ ] Benchmark local MeTTa, any DAS-backed implementation, and the baseline before selecting production infrastructure.

DAS is a proposed context-layer integration, not yet a production persistence or distributed-memory system. The broker must retrieve only the active scene subgraph and must not introduce persistent player profiling by default.

**Exit criteria**

- A new scenario can be authored and tested without changing engine code.
- Automated checks cover valid references, branch reachability, and required content fields.
- The initial scenario set passes content and safety review.
- The event, symbolic, and context-broker prototypes have explicit runtime and privacy boundaries.

> **HyperSprint #3 — Community Build demo target: November 29, 2026**  
> Deliver a playable `s01_the_lagging_teammate` loop, inspectable MeTTa/IONATION® bridge output, and Gamma deck alignment for the BGI Commons HyperSprint #3 Community Build demo.

### 3. Add structured reflection and evaluate symbolic reasoning

**Deliverables**

- A transparent record of the choice and perspectives considered, stored for the current session only.
- An optional MeTTa/AtomSpace proof of concept mapping documented scenario concepts to symbolic relations.
- A comparison against a simple rules-based baseline using fixed example scenarios.
- An explanation in the interface when the companion's interpretation is uncertain or incomplete.
- Evaluation of the IONATION®/PLN bridge and DAS context broker for correctness, latency, explainability, maintenance cost, and data minimization.

**Exit criteria**

- The proof of concept is evaluated against the baseline before adoption.
- Symbolic reasoning demonstrates concrete player or authoring value.
- No model, rule, bridge, broker, or logic component assigns a definitive moral score to a player.
- The scenario engine remains usable when Hyperon, PLN, IONATION® mappings, or DAS are unavailable.

**Decision gate:** Adopt MeTTa/AtomSpace, PLN, IONATION® mappings, or DAS-backed context only when evaluation demonstrates meaningful benefit over the simpler baseline and safety/privacy requirements are met.

### 4. Test cooperative play and improve the experience

**Deliverables**

- A small pilot with representative users and informed consent.
- Session-level feedback on clarity, agency, emotional tone, accessibility, and replay value.
- Edge-case review covering disagreement with the AI, ambiguous choices, and requests outside the scenario.
- Revisions to scenarios, companion behavior, onboarding, and safeguards based on observed results.

**Exit criteria**

- Participants understand that choices prompt reflection rather than measure character or train a general model.
- The companion handles disagreement respectfully and does not pressure players to disclose personal experiences.
- Major usability and safety issues have documented resolutions before expansion.

### 5. Decide whether persistent memory is warranted

**Deliverables**

- A written purpose and threat/privacy assessment for any cross-session data.
- A data-minimized design separating player identity from scenario analytics.
- Deletion and retention policy, access controls, and a visible consent and opt-out flow.
- Only if approved, a limited Omega Hive or DAS integration storing anonymized, high-level scenario events; raw conversation and identifying data remain excluded by default.

**Exit criteria**

- The feature has a clear player benefit that cannot be met with session-only state.
- Consent, retention, deletion, security, and governance have been reviewed before collection begins.
- The system works when memory is disabled, and users can inspect or remove eligible stored data.

**Decision gate:** Persistent memory is optional and must not block the core game. Do not collect data for a future alignment dataset without separately reviewed purpose, consent, governance, and user benefit.

### 6. Prepare a public beta and measure outcomes

**Deliverables**

- A stable prototype with onboarding, accessibility review, clear privacy information, and feedback reporting.
- A public explanation of the experience, its limitations, and optional data use.
- A release checklist for content review, reliability, incident response, and support.
- Post-beta prioritization based on evidence from players and maintainers.

**Exit criteria**

- Core scenarios work reliably across supported devices and can be completed without account creation.
- Feedback and safety reports have an owner and response process.
- The next release is scoped from beta evidence rather than presumed ecosystem impact.

## Measures of progress

Use observable measures alongside qualitative feedback:

- **Playability:** scenario completion, abandonment points, and reproducible branch coverage.
- **Comprehension:** understanding of the dilemma, choices, and consequences.
- **Agency and respect:** ability to disagree with the companion and decline to share personal information.
- **Quality:** scenario defects, accessibility issues, and safety concerns per test cycle.
- **Technical fit:** authoring effort, reliability, latency, baseline comparisons, and symbolic/context evaluation results.
- **Privacy:** amount of data collected, consent and deletion requests completed, and functionality with optional collection disabled.

These are product-quality signals, not measures of a player's morality, a model's empathy, or general AI alignment.

## Initial scope and non-goals

**In scope:** one playable scenario, a cooperative reflection loop, a small narrative framework, event hooks, a documented IONATION®/PLN symbolic bridge, the phase-one DAS-ready context-broker interface, and user testing.

**Not in the initial scope:** autonomous self-improvement, claims of preventing goal drift, broad deployment of MeTTa/PLN/IONATION® or DAS, cross-session behavioral profiling, production distributed memory, or publishing player-derived data as an alignment dataset.

## Dependencies and open decisions

- Active stack: the Python `tqfai` package, OpenCog Hyperon / MeTTa symbolic reasoning, the local/DAS AtomSpace context broker, and the web client/API.
- Confirm the intended age range and appropriate consent/review process before recruiting players.
- Define accessibility requirements and supported languages before expanding scenario content.
- Keep the deterministic Python baseline as a fallback and benchmark reference.
- Treat MeTTa/AtomSpace, PLN, IONATION®, DAS, and Omega Hive as proposed or experimental integrations until prototypes demonstrate value and privacy requirements are met.
- Open decisions: finalize client-server deployment targets and the DAS serialization schema.
- Confirm what DAS means operationally for this project—context transport, distributed AtomSpace access, persistence, or another boundary—before committing to a production architecture.
