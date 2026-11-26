"""Shared interface for TQFAI's symbolic reasoner and deterministic fallback.

The engine asks a Reasoner to interpret a choice so the companion can reflect it
back to the player. OpenCog Hyperon MeTTa is the core symbolic reasoning layer;
``RulesBaseline`` is its transparent stdlib fallback and benchmark reference.
Both implementations satisfy this interface.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from ..companions import Companion
from ..scenario import Choice, Scene


@dataclass
class Interpretation:
    companion_note: str
    perspectives: list[str] = field(default_factory=list)
    uncertain: bool = False
    source: str = "baseline"

    def to_dict(self) -> dict:
        return {
            "companion_note": self.companion_note,
            "perspectives": list(self.perspectives),
            "uncertain": self.uncertain,
            "source": self.source,
        }


class Reasoner(Protocol):
    name: str

    def interpret(
        self, scene: Scene, choice: Choice, state: dict[str, int], companion: Companion
    ) -> Interpretation: ...
