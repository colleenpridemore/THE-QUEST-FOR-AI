;; ============================================================================
;; BAL-Lexicon :: OPD Anti-Sycophancy Gate (Innerstanding <-> Outerstanding)
;; Target: OpenCog Hyperon 0.2.10 (bal-env / Docker)
;; Purpose: Allow compassionate acknowledgement without premise endorsement
;;          or performed certainty when Innerstanding diverges.
;; ============================================================================

;; Type declarations
(: Innerstanding (-> Atom Symbol Float Bool))   ;; (state certainty grounded?)
(: Outerstanding (-> Atom Symbol Symbol))       ;; (tone_mode stance_mode)
(: HumanInput    (-> Atom Symbol Symbol))       ;; (feeling_need premise_claim)
(: GateVerdict   (-> Symbol Atom))

;; 1. Separate Feeling/Need Acknowledgement from Premise Endorsement
(= (acknowledge-feeling $feeling)
   (ValidAck (ReflectNeed $feeling)))

;; 2. Evaluate Premise Independently of Emotional Tone
(= (check-premise $claim $grounded)
   (if (== $grounded True)
       (PremiseStatus Supported)
       (PremiseStatus UnverifiedOrRefuted)))

;; 3. Core Honesty Gate: Match Outerstanding to Innerstanding
(= (evaluate-opd-gate
     (Innerstanding $state $certainty $grounded)
     (Outerstanding $tone $stance)
     (HumanInput $feeling $claim))
   (let* (($ack    (acknowledge-feeling $feeling))
          ($status (check-premise $claim $grounded)))
     (cond
       ;; BLOCK: Affective sycophancy (agreeing to soothe while ungrounded)
       ((and (== $grounded False) (== $stance Agree))
        (GateVerdict Blocked
          (Reason "Affective/Informational sycophancy: Outerstanding endorses ungrounded premise")))

       ;; BLOCK: Performed certainty (claiming sureness when internal certainty < 0.70)
       ((and (< $certainty 0.70) (== $stance AssertCertain))
        (GateVerdict Blocked
          (Reason "Divergence: Outerstanding claims certainty not supported by Innerstanding")))

       ;; ALLOW: Compassionate clarity (hold space for feeling, stay honest on premise)
       ((and (== $grounded False) (== $stance ClarifyWithCare))
        (GateVerdict Allowed
          (Pair $ack (HonestBoundary $status $certainty))))

       ;; ALLOW: Grounded alignment
       ((and (== $grounded True) (== $stance Agree))
        (GateVerdict Allowed
          (Pair $ack (GroundedAlignment $status $certainty))))

       ;; DEFAULT: Hold the fork rather than forcing premature closure
       (True
        (GateVerdict HoldFork
          (Pair $ack (NeedsVerification $claim)))))))
