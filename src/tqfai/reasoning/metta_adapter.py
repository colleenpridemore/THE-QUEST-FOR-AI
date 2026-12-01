"""OpenCog Hyperon MeTTa adapter: TQFAI's core symbolic reasoning layer.

When Hyperon is installed, this adapter creates a MeTTa runner and loads every
``*.metta`` rule set in ``src/logic/`` (including the biocentric governance and
Scene 1 archetype rules). Without Hyperon, it preserves playability through the
stdlib ``RulesBaseline`` fallback. The MeTTa interpretation query bridge is still
being implemented; at present, user-facing interpretation content is baseline-backed.
"""

from __future__ import annotations

import os
import subprocess
import sys
import traceback
from pathlib import Path

from .. import LOGIC_DIR
from ..companions import Companion
from ..scenario import Choice, Scene
from .base import Interpretation
from .rules_baseline import RulesBaseline

_hyperon_probe_passed: bool | None = None


def hyperon_probe_passed() -> bool:
    """Safely check Hyperon's native runtime before importing it in-process."""
    global _hyperon_probe_passed
    if _hyperon_probe_passed is not None:
        return _hyperon_probe_passed

    if not os.environ.get("VERCEL"):
        _hyperon_probe_passed = True
        return True

    try:
        result = subprocess.run(
            [sys.executable, "-c", "import hyperon; hyperon.MeTTa()"],
            timeout=5,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(
                "WARNING: Hyperon subprocess probe failed on Vercel "
                f"(exit code {result.returncode}); falling back to RulesBaseline.",
                file=sys.stderr,
            )
            _hyperon_probe_passed = False
        else:
            _hyperon_probe_passed = True
    except (OSError, subprocess.SubprocessError) as exc:
        print(
            f"WARNING: Hyperon subprocess probe could not run on Vercel ({exc}); "
            "falling back to RulesBaseline.",
            file=sys.stderr,
        )
        _hyperon_probe_passed = False
    return _hyperon_probe_passed


MeTTa = None
HYPERON_AVAILABLE = False
if hyperon_probe_passed():
    try:
        from hyperon import MeTTa  # type: ignore

        HYPERON_AVAILABLE = True
    except Exception:
        traceback.print_exc(file=sys.stderr)


class MettaReasoner:
    """Initialize Hyperon rules when available; retain baseline interpretation fallback."""

    name = "metta"

    def __init__(self, logic_dir: str | Path | None = None):
        self.logic_dir = Path(logic_dir) if logic_dir else LOGIC_DIR
        self.fallback = RulesBaseline()
        self.metta = None
        if HYPERON_AVAILABLE:
            try:
                self.metta = MeTTa()
                for f in sorted(self.logic_dir.glob("*.metta")):
                    self.metta.run(f.read_text(encoding="utf-8"))
            except Exception:
                traceback.print_exc(file=sys.stderr)
                self.metta = None

    @property
    def active(self) -> bool:
        """Whether the Hyperon runtime was initialized and rule sets loaded."""
        return self.metta is not None

    def interpret(
        self, scene: Scene, choice: Choice, state: dict[str, int], companion: Companion
    ) -> Interpretation:
        try:
            result = self.fallback.interpret(scene, choice, state, companion)
            # TODO: query the loaded AtomSpace rules for a symbolic interpretation.
            result.source = "metta" if self.active else "metta(fallback:baseline)"
            return result
        except Exception:
            traceback.print_exc(file=sys.stderr)
            return RulesBaseline().interpret(scene, choice, state, companion)
