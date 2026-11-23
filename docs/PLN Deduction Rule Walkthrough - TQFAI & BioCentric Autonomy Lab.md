# **PLN Deduction Rule Walkthrough: Chaining Truth Values in MeTTa**

Context: Technical explanation of the Probabilistic Logic Networks (PLN) / Non-Axiomatic Logic (NAL) deduction rule snippet from The Quest for AI (TQFAI) and BioCentric Autonomy Lab.

# **Reference MeTTa Code Snippet**

a  
(\$num    (\* (- 1.0 \$sAB) (- \$sC (\* \$sbSafe \$sBC))))  
(\$den    (- 1.0 \$sbSafe))  
(\$sAC    (clamp (+ \$term1 (/ \$num \$den)) 0.0 1.0))  
(\$cAC    (\* (safe-c \$cAB) (safe-c \$cBC))))  
(STV \$sAC \$cAC)))

```

## 1. The Big Picture: Chaining Two Links (A -> B and B -> C)

In plain English, this rule answers:
"If premise A -> B has truth-value ($sAB, $cAB) and premise B -> C has truth-value ($sBC, $cBC), and we also have background/base-rate or contextual evidence $sC and safety guard $sbSafe, what is the combined truth-value ($sAC, $cAC) of A -> C?"

Consider an empathy and relational chain in The Quest for AI or BioCentric Autonomy Lab:
* **A -> B**: A player or agent shows high emotional tension (f2-threat or f4-shame), which points to an unmet safety or dignity need.
* **B -> C**: Meeting that need through attuned stewardship (vouch-for-felt-reality) lowers systemic drift and increases resonance.
* **A -> C**: Responding with attuned stewardship in this high-tension state supports relational coherence.

Because neither link is 100% certain in a living system, PLN tracks two numbers per claim inside a Simple Truth Value (STV):
* **Strength** ($s \in [0, 1]$): How strongly the claim holds (degree of truth or probability).
* **Confidence** ($c \in [0, 1]$): How much weight or evidence backs that strength (how trustworthy the estimate is).

## 2. Line-by-Line Walkthrough

### Line 1: $num (The Numerator / Residual Adjustment)
`($num (* (- 1.0 $sAB) (- $sC (* $sbSafe $sBC))))`
* `(- 1.0 $sAB)` is the complement of strength $sAB—how much room or remaining uncertainty is left over from the first link.
* `(* $sbSafe $sBC)` scales the second link's strength ($sBC) by a safe bound factor ($sbSafe), and `(- $sC ...)` compares that against a target or reference strength $sC.
* Multiplying them produces a weighted adjustment term showing how much the leftover uncertainty from A -> B shifts the result given B -> C and context $sC.

### Line 2: $den (The Denominator / Normalization Factor)
`($den (- 1.0 $sbSafe))`
* Normalizes the adjustment against $1.0 - \$sbSafe$.
* **Division-by-zero safeguard**: If $sbSafe ever equals 1.0, `(- 1.0 $sbSafe)` becomes 0.0, and `(/ $num $den)` would divide by zero. $sbSafe must be clamped strictly below 1.0 (for example, $\le 0.99$) so $den remains strictly positive.

### Line 3: $sAC (Final Strength, Clamped to [0.0, 1.0])
`($sAC (clamp (+ $term1 (/ $num $den)) 0.0 1.0))`
* Takes the primary deduction term ($term1, defined immediately above this block in the full function), adds the residual ratio `(/ $num $den)`, and passes the sum through `(clamp ... 0.0 1.0)`.
* Clamping guarantees the resulting strength never drifts below 0.0 (impossible/false) or above 1.0 (certain/true), even when combining multiple noisy signals.

### Line 4: $cAC (Final Confidence)
`($cAC (* (safe-c $cAB) (safe-c $cBC)))`
* Runs each input confidence ($cAB and $cBC) through `(safe-c ...)`—a helper that keeps confidence values safely within valid bounds—and multiplies them together.
* In a multi-step chain (A -> B -> C), multiplying confidences ensures that if either link has low confidence, the chained conclusion does not claim higher confidence than its weakest link.

### Line 5: (STV $sAC $cAC) (Returning the Truth Value)
`(STV $sAC $cAC)`
* Packages the newly computed strength and confidence back into a single STV atom so downstream MeTTa rules can compare, revise, or gate actions on it.

## 3. Architectural Role in TQFAI MeTTa Modules

* `src/logic/ionation_empathy_bridge.metta`: Maps IONATION® frequency primitives to qualia states and assigns initial priority truth-values via `empathy-priority-stv`.
* `src/logic/biocentric_rules.metta`: Uses `update-node-stv` with `(pln-revision $prior $obs)` to combine two estimates of the same claim (updating a prior belief with new environmental drift observation $P_t$).
* `src/logic/pln_empathy.metta`: Uses PLN deduction (the snippet above) to chain two inferential links (A -> B and B -> C), such as chaining IONATION® signal -> NVC/Biocentric need with NVC/Biocentric need -> relational repair outcome.

Via Gemini3.5 and Colleen Pridemore 2026.11.23
```

