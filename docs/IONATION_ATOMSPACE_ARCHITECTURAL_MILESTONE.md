# Architectural Milestone: IONATION® in TQFAI's Symbolic Reasoning Path

**Date:** 2026-11-23  
**Status:** Symbolic bridge documented in MeTTa rules  
**Scope:** IONATION® → qualia → NVC needs → truth values → biocentric reasoning

## Milestone statement

TQFAI now represents an IONATION®-inspired frequency-to-qualia bridge in its OpenCog Hyperon MeTTa rule set. Frequency primitives map to qualitative states, those states map to nonviolent communication (NVC) needs, and empathy-priority estimates carry strength and confidence values for downstream symbolic reasoning.

This is an integration milestone for the repository's symbolic rule layer—not a claim that the current application executes an end-to-end AtomSpace inference pipeline. The current adapter loads MeTTa rules, while its companion interpretation query remains a scaffold that returns baseline-backed interpretation content.

## Documented architecture flow

```text
IONATION® frequency primitive
  ↓
qualia state
  ↓
NVC need
  ↓
empathy-priority truth value (strength, confidence)
  ↓
PLN deduction or revision concepts
  ↓
biocentric scenario reasoning
```

## Components

- [`src/logic/ionation_empathy_bridge.metta`](../src/logic/ionation_empathy_bridge.metta)
  - Declares frequency primitive, qualia, NVC need, action, and orientation types.
  - Maps frequency primitives to qualitative states and qualia states to NVC needs.
  - Assigns truth-value-weighted empathy priorities.
- [`src/logic/biocentric_rules.metta`](../src/logic/biocentric_rules.metta)
  - Imports the empathy bridge and defines biocentric scenario evaluation and governance rules.
  - Includes truth-value revision and deduction-related logic.
- [PLN deduction rule walkthrough](./PLN%20Deduction%20Rule%20Walkthrough%20-%20TQFAI%20%26%20BioCentric%20Autonomy%20Lab.md)
  - Explains strength/confidence chaining for a derived conclusion.

## Integration boundaries

- The deterministic Python baseline remains the fallback and benchmark reference.
- Session state remains transient by default; this milestone does not add persistent memory.
- No sentience, human equivalence, moral authority, or autonomous goal formation is implied.
- Relational interpretations are not definitive judgments of a player's character.

## Validation and next steps

Before treating the bridge as production-ready for scenario interpretation, validate that:

1. Hyperon loads the bridge and biocentric rule files successfully.
2. Frequency-to-qualia and qualia-to-NVC mappings are covered by test cases.
3. Strength and confidence values remain in valid bounds, including edge cases in deduction.
4. Safety guards prevent invalid division and overconfident results.
5. Symbolic outputs are compared with the deterministic baseline on fixed scenarios.
6. Safety review confirms interpretations remain non-coercive and age-appropriate.

## Significance

The milestone gives IONATION® concepts a structured, inspectable representation in TQFAI's MeTTa rule layer, creating a foundation for evaluation and future application-level integration.
