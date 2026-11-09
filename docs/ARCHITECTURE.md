# Architecture

```text
 content/                       src/tqfai/
 ├─ scenarios/*.json  ──load──▶ scenario/   model · loader · validator
 └─ companions.json   ──load──▶ companions/ registry
                                    │
                                    ▼
                               engine/      NarrativeEngine (deterministic)
                                 │   ▲
                   interpret()   │   │ Interpretation
                                 ▼   │
                               reasoning/   RulesBaseline (default)
                                            MettaReasoner (optional, src/logic/*.metta)
                                    │
                               session/     Session + ReflectionLog (memory only)
                                    │
                 ┌──────────────────┼───────────────────┐
                 ▼                  ▼                   ▼
             cli.py play       api/server.py       tests/ (unittest)
             (terminal)        JSON over HTTP        + CI
                                    │
                                    ▼
                         web/ · WebXR · Unity clients
```

## Principles

1. **Content is data.** New scenes never need engine changes (ROADMAP milestone 2).
2. **Deterministic.** Same choices → same outcome. Makes testing and review possible.
3. **Reasoners are pluggable.** MeTTa must beat the transparent baseline before it is adopted (ROADMAP decision gate).
4. **World state, not player scores.** `entropy`, `connection`, `shade` describe the Sporelands network. Nothing measures a child's morality.
5. **Privacy by default.** Sessions are in-memory, random ids, no names/ages/free text. Persistent memory (Omega Hive) is out of scope until milestone 5 review.
6. **Stdlib only** for the core so every teammate can run it with plain Python 3.10+.

## Legacy prototypes

`src/engine/metta_connector.py`, `run_archetype_simulation.py`, `test_archetype_simulation.py` and
`test_metta.py` are the original exploration scripts; they are left untouched. The new package reads the
same `src/logic/*.metta` files through `tqfai.reasoning.MettaReasoner`, and archetype data now lives in
one place (`content/companions.json`).
