from abc import ABC, abstractmethod
from pathlib import Path
from typing import Iterable, List, Optional
from hyperon import MeTTa


class ContextBroker(ABC):
    """DAS-ready interface for scoped relational reasoning in TQFAI."""

    @abstractmethod
    def load_metta_file(self, filepath: str | Path) -> None:
        """Ingest a .metta rule or archetype file into the active AtomSpace."""
        raise NotImplementedError

    @abstractmethod
    def assert_relation(self, atom_expr: str) -> List[str]:
        """Add a relational atom/link (e.g., '(trust Bram Lumi 0.72)')."""
        raise NotImplementedError

    @abstractmethod
    def get_active_context(
        self,
        scenario_id: str,
        entities: Iterable[str],
        query_patterns: Optional[Iterable[str]] = None,
    ) -> dict:
        """Retrieve only the scoped subgraph relevant to the active scene."""
        raise NotImplementedError


class LocalMeTTaContextBroker(ContextBroker):
    """Phase 1 in-memory Hyperon/MeTTa implementation (1:1 DAS atom compatible)."""

    def __init__(self, metta: Optional[MeTTa] = None) -> None:
        self.metta = metta or MeTTa()

    def load_metta_file(self, filepath: str | Path) -> None:
        path = Path(filepath)
        code = path.read_text(encoding="utf-8")
        self.metta.run(code)

    def assert_relation(self, atom_expr: str) -> List[str]:
        # Mirrors AtomDB link insertion; wrapping in '!' evaluates or asserts cleanly
        expr = atom_expr.strip()
        if not expr.startswith("!"):
            expr = f"!(add-atom &self {expr})"
        results = self.metta.run(expr)
        return [str(r) for r in results]

    def get_active_context(
        self,
        scenario_id: str,
        entities: Iterable[str],
        query_patterns: Optional[Iterable[str]] = None,
    ) -> dict:
        entity_list = list(entities)
        patterns = list(query_patterns) if query_patterns else [
            f"!(match &self (scenario-link {scenario_id} $rel $target) ($rel $target))",
        ]

        # Also pull direct binary/ternary links involving any active entity
        for ent in entity_list:
            patterns.append(f"!(match &self ($pred {ent} $other) ($pred {ent} $other))")
            patterns.append(f"!(match &self ($pred $other {ent}) ($pred $other {ent}))")

        scoped_atoms: List[str] = []
        for pat in patterns:
            for batch in self.metta.run(pat):
                for atom in batch:
                    rendered = str(atom)
                    if rendered and rendered != "[]" and rendered not in scoped_atoms:
                        scoped_atoms.append(rendered)

        return {
            "scenario_id": scenario_id,
            "entities": entity_list,
            "active_atoms": scoped_atoms,
        }
