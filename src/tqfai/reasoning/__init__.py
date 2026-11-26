"""TQFAI reasoning layer and reasoner selection.

OpenCog Hyperon MeTTa is the core symbolic reasoning layer. Automatic selection
uses it when Hyperon is installed; otherwise the transparent stdlib RulesBaseline
provides deterministic fallback behavior and a benchmark reference. Pass
``baseline`` explicitly to select the fallback even when Hyperon is available.
"""

from .base import Interpretation, Reasoner
from .llm import LLMReasoner
from .metta_adapter import HYPERON_AVAILABLE, MettaReasoner
from .rules_baseline import RulesBaseline


def get_reasoner(name: str = "auto") -> Reasoner:
    """Return the requested reasoner, preferring Hyperon in automatic mode."""
    if name == "auto":
        return MettaReasoner() if HYPERON_AVAILABLE else RulesBaseline()
    if name == "baseline":
        return RulesBaseline()
    if name == "llm":
        return LLMReasoner()
    if name == "metta":
        return MettaReasoner()
    raise ValueError(f"Unknown reasoner '{name}' (expected 'auto', 'baseline', or 'metta')")


__all__ = ["HYPERON_AVAILABLE", "Interpretation", "LLMReasoner", "MettaReasoner", "Reasoner", "RulesBaseline", "get_reasoner"]
