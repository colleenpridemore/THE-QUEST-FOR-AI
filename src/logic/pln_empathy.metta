; =====================================================================
; THE QUEST FOR AI (TQFAI) - PLN EMPATHY & RESONANCE MATH
; =====================================================================

; --- Lookahead & Safe Clamping ---
(= (pln-k) 1.0)
(= (clamp $x $lo $hi)
   (if (< $x $lo) $lo
       (if (> $x $hi) $hi $x)))

(= (safe-c $c) (clamp $c 0.0001 0.9999))

; --- Confidence <-> Evidence Count ---
(= (conf->count $c)
   (let $sc (safe-c $c)
     (/ (* (pln-k) $sc) (- 1.0 $sc))))

(= (count->conf $n)
   (/ $n (+ $n (pln-k))))

; --- PLN Revision: Merge Two Independent Observations (STV $s1 $c1) & (STV $s2 $c2) ---
(= (pln-revision (STV $s1 $c1) (STV $s2 $c2))
   (let* (($n1   (conf->count $c1))
          ($n2   (conf->count $c2))
          ($ntot (+ $n1 $n2))
          ($sRev (/ (+ (* $n1 $s1) (* $n2 $s2)) $ntot))
          ($cRev (count->conf $ntot)))
     (STV $sRev $cRev)))

; --- PLN Deduction: (A->B) and (B->C) with Priors $sB, $sC ---
(= (pln-deduction (STV $sAB $cAB) (STV $sBC $cBC) $sB $sC)
   (let* (($sbSafe (clamp $sB 0.0001 0.9999))
          ($term1  (* $sAB $sBC))
          ($num    (* (- 1.0 $sAB) (- $sC (* $sbSafe $sBC))))
          ($den    (- 1.0 $sbSafe))
          ($sAC    (clamp (+ $term1 (/ $num $den)) 0.0 1.0))
          ($cAC    (* (safe-c $cAB) (safe-c $cBC))))
     (STV $sAC $cAC)))
