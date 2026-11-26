# How the Code Fits Together

TQFAI is designed as a BioCentric Autonomy Lab / SingularityNET ecosystem build. OpenCog Hyperon MeTTa is the core symbolic reasoning layer; the deterministic Python reasoner provides a transparent stdlib fallback and benchmark reference.

```text
 content/                       src/tqfai/
 ├─ scenarios/*.json  ──load──▶ scenario/   model · loader · validator
 └─ companions.json   ──load──▶ companions/ registry
                                     │
                                     ▼
                                engine/      NarrativeEngine (deterministic flow)
                                  │   ▲
                    interpret()   │   │ Interpretation
                                  ▼   │
                                reasoning/   automatic selection
                                  │
                  ┌───────────────┴────────────────────┐
                  ▼                                    ▼
       MettaReasoner (core layer)         RulesBaseline (stdlib fallback)
       Hyperon available: load all        no Hyperon, explicit --reasoner
       src/logic/*.metta rule sets        baseline, or benchmark reference
                  │
                  ├─ biocentric_rules.metta
                  └─ scene1_archetypes.metta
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

## Reasoner selection and runtime

- **Automatic mode is the default.** `get_reasoner("auto")` selects `MettaReasoner` when the Hyperon Python package is available; otherwise it selects `RulesBaseline`.
- **MeTTa is the core symbolic reasoning layer.** `MettaReasoner` loads every `*.metta` file in `src/logic/` in sorted order, including `biocentric_rules.metta` and `scene1_archetypes.metta`.
- **RulesBaseline is the stdlib fallback and benchmark reference.** It keeps terminal use and CI dependency-free and provides deterministic behavior when Hyperon is unavailable.
- **Explicit fallback:** use `python -m tqfai play --reasoner baseline` or `python -m tqfai serve --reasoner baseline` to select the baseline even when Hyperon is installed. `python -m tqfai eval` runs the fixed evaluation cases against both reasoners.

The current `MettaReasoner` initializes Hyperon and loads the symbolic rule sets when available. Its companion interpretation query is not yet wired to those rules: for now, `interpret()` obtains its user-facing interpretation from `RulesBaseline` and labels the source according to whether the MeTTa runner is active. This implementation status does not change the project's architectural role for Hyperon as the core symbolic layer.

## Principles

1. **Content is data.** New scenes should not require engine changes (ROADMAP milestone 2).
2. **Deterministic baseline.** The same input produces the same fallback outcome, supporting tests, review, and comparisons.
3. **Symbolic reasoning at the core.** Hyperon MeTTa rule sets express TQFAI's biocentric governance and scene archetype logic. The baseline remains available as a fallback and benchmark reference.
4. **World state, not player scores.** `entropy`, `connection`, and `shade` describe the Sporelands network. Nothing measures a child's morality.
5. **Privacy by default.** Sessions are in-memory, use random IDs, and do not request names, ages, or free text. Persistent memory (Omega Hive) is out of scope until milestone 5 review.
6. **Stdlib fallback.** The baseline path runs with plain Python 3.10+; Hyperon is installed separately using the `metta` optional dependency extra.

## Legacy prototypes

`src/engine/metta_connector.py`, `run_archetype_simulation.py`, `test_archetype_simulation.py`, and `test_metta.py` are the original exploration scripts; they are left untouched. The package reasoner reads `src/logic/*.metta` through `tqfai.reasoning.MettaReasoner`, and archetype data is also represented in `content/companions.json`.
