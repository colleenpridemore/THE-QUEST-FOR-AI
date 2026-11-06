from .base import Interpretation, Reasoner
from .metta_adapter import HYPERON_AVAILABLE, MettaReasoner
from .rules_baseline import RulesBaseline


def get_reasoner(name: str = "baseline") -> Reasoner:
    if name == "baseline":
        return RulesBaseline()
    if name == "metta":
        return MettaReasoner()
    raise ValueError(f"Unknown reasoner '{name}' (expected 'baseline' or 'metta')")


__all__ = ["HYPERON_AVAILABLE", "Interpretation", "MettaReasoner", "Reasoner", "RulesBaseline", "get_reasoner"]
