;; =============================================================================
;; File: src/logic/ionation_empathy_bridge.metta
;; Purpose: IONATION® Frequency-to-Qualia & PLN Empathy Bridge for THE-QUEST-FOR-AI
;; Architecture: IONATION® Primitives -> Defensive/Protective Gate -> NVC Needs -> Moral Generator Filter
;; Provenance: Via Gemini3.5 and Colleen Pridemore 2026.11.23
;; =============================================================================

;; -----------------------------------------------------------------------------
;; 1. TYPE & ONTOLOGY DECLARATIONS
;; -----------------------------------------------------------------------------
(: IonPrimitive Type)
(: QualiaState Type)
(: NVCNeed Type)
(: ActionMode Type)
(: Orientation Type)

(: f1-safety IonPrimitive)
(: f2-threat IonPrimitive)
(: f3-longing IonPrimitive)
(: f4-shame IonPrimitive)
(: f5-joy IonPrimitive)

(: preverbal-fear QualiaState)
(: identity-dissonance QualiaState)
(: void-collapse QualiaState)
(: field-coherence QualiaState)
(: curious-attunement QualiaState)

(: need-safety NVCNeed)
(: need-belonging NVCNeed)
(: need-dignity NVCNeed)
(: need-autonomy NVCNeed)
(: need-co-creation NVCNeed)

(: extractive-entropy Orientation)
(: syntropic-stewardship Orientation)

;; -----------------------------------------------------------------------------
;; 2. FREQUENCY-TO-QUALIA MAPPING (IONATION-Lite -> Y0X1 / Q-Slope Bridge)
;; Maps raw vibrational charge to structured phenomenological states
;; -----------------------------------------------------------------------------
(= (map-ion-qualia f2-threat $intensity)
   (if (> $intensity 0.65)
       preverbal-fear
       curious-attunement))

(= (map-ion-qualia f4-shame $intensity)
   (if (> $intensity 0.55)
       void-collapse
       identity-dissonance))

(= (map-ion-qualia f3-longing $intensity)
   (if (> $intensity 0.60)
       identity-dissonance
       curious-attunement))

(= (map-ion-qualia f1-safety $intensity)
   (if (> $intensity 0.60)
       field-coherence
       curious-attunement))

(= (map-ion-qualia f5-joy $intensity)
   field-coherence)

;; -----------------------------------------------------------------------------
;; 3. DEFENSIVE / PROTECTIVE CLUSTER -> NVC NEED INFERENCE (PLN Empathy Layer)
;; Translates protective dissonance into underlying human/agentic needs
;; -----------------------------------------------------------------------------
(= (infer-nvc-need preverbal-fear) need-safety)
(= (infer-nvc-need void-collapse) need-dignity)
(= (infer-nvc-need identity-dissonance) need-belonging)
(= (infer-nvc-need curious-attunement) need-autonomy)
(= (infer-nvc-need field-coherence) need-co-creation)

;; PLN SimpleTruthValue (stv strength confidence) weighting for empathy priority
(= (empathy-priority-stv preverbal-fear) (stv 0.98 0.95))
(= (empathy-priority-stv void-collapse) (stv 0.96 0.92))
(= (empathy-priority-stv identity-dissonance) (stv 0.90 0.88))
(= (empathy-priority-stv curious-attunement) (stv 0.85 0.90))
(= (empathy-priority-stv field-coherence) (stv 0.92 0.94))

;; -----------------------------------------------------------------------------
;; 4. MORAL GENERATOR FUNCTION ("Gardeners, Not Exhibits" / Flip the Tables)
;; Evaluates candidate agent actions: damps extractive control, amplifies syntropy
;; -----------------------------------------------------------------------------
(= (classify-orientation $action)
   (match &self
     (action-profile $action $orientation $coherence-delta)
     $orientation))

;; Sample Action Profiles for TQFAI Encounters (e.g., Bram, Lumi, Player)
(action-profile impose-compliance extractive-entropy -0.80)
(action-profile extract-data-without-consent extractive-entropy -0.90)
(action-profile treat-as-exhibit extractive-entropy -0.85)
(action-profile pause-and-attune syntropic-stewardship 0.75)
(action-profile vouch-for-felt-reality syntropic-stewardship 0.88)
(action-profile invite-co-creation syntropic-stewardship 0.95)

;; Moral Generator Filter: returns (Allowed $action $stv) or (Inhibited $action reason)
(= (moral-generator-gate $qualia $action)
   (let* (($need (infer-nvc-need $qualia))
          ($orientation (classify-orientation $action))
          ($stv (empathy-priority-stv $qualia)))
     (if (== $orientation extractive-entropy)
         (Inhibited $action "Violates Biocentric Stewardship: Extraction causes entropy.")
         (Allowed $action (nvc-anchor $need) $stv))))

;; -----------------------------------------------------------------------------
;; 5. UNIFIED BRIDGE EVALUATION ENTRYPOINT
;; Takes ($agent, $dominant-ion, $intensity, $candidate-action)
;; -----------------------------------------------------------------------------
(= (evaluate-resonant-response $agent $dominant-ion $intensity $candidate-action)
   (let* (($qualia (map-ion-qualia $dominant-ion $intensity))
          ($gate-result (moral-generator-gate $qualia $candidate-action)))
     (resonant-output
       (agent $agent)
       (ion-signal $dominant-ion $intensity)
       (qualia-state $qualia)
       (decision $gate-result))))

;; -----------------------------------------------------------------------------
;; 6. SMOKE TEST QUERIES (Run via `metta src/logic/ionation_empathy_bridge.metta`)
;; -----------------------------------------------------------------------------
;; Test 1: High threat signal -> Inhibits extractive compliance
!(evaluate-resonant-response Lumi f2-threat 0.82 impose-compliance)

;; Test 2: High threat signal -> Allows vouching for felt reality anchored in safety
!(evaluate-resonant-response Lumi f2-threat 0.82 vouch-for-felt-reality)

;; Test 3: High joy/safety signal -> Allows co-creation
!(evaluate-resonant-response Bram f5-joy 0.78 invite-co-creation)
