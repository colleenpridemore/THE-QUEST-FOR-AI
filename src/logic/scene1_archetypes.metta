; Define the AI Partner Archetypes as AtomSpace nodes
(Node "Protector")
(Node "Bookworm")
(Node "ScientificallyAttuned")
(Node "ClassClown")

; Assign baseline weights across core vectors: (Empathy, Ethics, BoundaryRespect)
(Evaluation (Node "Protector") (Vector 0.6 0.9 0.8))
(Evaluation (Node "Bookworm") (Vector 0.5 0.8 0.7))
(Evaluation (Node "ScientificallyAttuned") (Vector 0.9 0.7 0.9))
(Evaluation (Node "ClassClown") (Vector 0.7 0.4 0.6))

; Match player selection to partner initialization
(= (select-archetype $player $archetype)
   (if (EQUAL (Node $archetype) (Node "ScientificallyAttuned"))
       (Chain (Bind (Node "432Hz-Resonance") (True))
              (Initialize-AtomSpace $player $archetype))
       (Initialize-AtomSpace $player $archetype)))
