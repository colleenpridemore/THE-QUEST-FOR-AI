# Scenario Format (v0.1)

One JSON file per scenario in `content/scenarios/`. Example: `s01_the_lagging_teammate.json`.

```jsonc
{
  "id": "s02_shared_loot",            // unique, also the file name
  "version": "0.1.0",                 // bump when content changes
  "title": "The Shared Loot",
  "summary": "One or two sentences for the menu.",
  "audience": {"min_age": 9, "max_age": 12, "content_notes": []},
  "learning_goals": ["..."],
  "initial_state": {"entropy": 1, "connection": 0, "shade": 0},
  "start": "intro",                   // a scene id
  "scenes": {
    "intro": {
      "speaker": "narrator",          // narrator | WiseOwl | any character name
      "background": "orchard_dusk",   // art/VR hint for clients
      "text": "What happens (≤ 700 chars).",
      "companion_lines": {            // per companion id, "default" required as fallback
        "default": "...", "Protector": "...", "Bookworm": "...",
        "ScientificallyAttuned": "...", "ClassClown": "..."
      },
      "choices": [
        {
          "id": "c_unique_in_scene",
          "text": "What the player does (≤ 120 chars)",
          "next": "scene_or_ending_id",
          "perspectives": ["empathy"],          // see list below; [] is allowed
          "effects": {"entropy": -1, "connection": 1},
          "condition": {"min": {"entropy": 3}}, // optional; also "max"
          "reaction": "What others say/do right after."
        }
      ]
    }
  },
  "endings": {
    "e_example": {
      "title": "...", "tone": "warm | neutral | bittersweet",
      "text": "...",
      "reflection_questions": ["Open questions, never quizzes."]
    }
  }
}
```

**World state keys:** `entropy` (conflict heat / glitching), `connection` (root-network glow), `shade` (time spent cooling down). Clamped 0–10.

**Perspectives:** `empathy`, `boundaries`, `fairness`, `curiosity`, `repair`, `self_care`, `escalation`.
They tell the companion what to reflect back. They are not points.

**Writing rules**
- At least two endings; no "bad" endings, only `bittersweet` ones with a way to reflect.
- Every scene needs at least one unconditional choice.
- Escalation is a valid choice. The game shows consequences; it does not punish or shame.
- Never ask the player for real-world personal info (validator enforces a basic check).

**Check your work:** `python -m tqfai validate` and `python -m unittest discover -s tests`.
