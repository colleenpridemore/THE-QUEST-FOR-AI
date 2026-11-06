# Client API (v0.1)

Run: `python -m tqfai serve --port 8787` → `http://127.0.0.1:8787`. JSON in, JSON out, CORS open for local dev.

| Method | Path | Body | Returns |
|---|---|---|---|
| GET | `/health` | – | `{ok, version, reasoner}` |
| GET | `/companions` | – | `{companions: [...], guide}` |
| GET | `/scenarios` | – | `{scenarios: [{id, title, summary, version, audience, learning_goals}]}` |
| POST | `/sessions` | `{scenario_id, companion_id}` | **View** (201) |
| GET | `/sessions/{id}` | – | **View** |
| POST | `/sessions/{id}/choose` | `{choice_id}` | **View** + `last` |

Errors: HTTP 400/404 with `{"error": "friendly message"}` — safe to show to the player.

## View
```json
{
  "session_id": "8f1c...",
  "scenario": {"id": "s01_the_lagging_teammate", "title": "The Lagging Teammate", "version": "0.1.0"},
  "companion": {"id": "Bookworm", "name": "Lumi", "title": "...", "style": "...", "mechanic": "...", "greeting": "...", "weights": {}},
  "state": {"entropy": 1, "connection": 0, "shade": 0},
  "finished": false,
  "scene": {
    "id": "intro", "speaker": "narrator", "background": "orchard_dusk",
    "text": "...", "companion_line": "...",
    "choices": [{"id": "c_ask_pip", "text": "..."}]
  },
  "last": {
    "choice_id": "c_ask_pip", "reaction": "...",
    "companion_note": "...", "perspectives": ["curiosity", "empathy"],
    "uncertain": false, "source": "baseline"
  }
}
```
When `finished` is `true`, `scene` is replaced by:
```json
"ending": {"id": "e_mycelial", "title": "...", "text": "...", "tone": "warm",
           "reflection_questions": ["..."], "perspectives_used": {"empathy": 2}, "path": ["c_ask_pip", "..."]}
```

**Client suggestions:** map `state.entropy` → glitch/noise intensity, `state.connection` → root glow,
`background` → environment, and show `last.uncertain` as "I might be wrong" on the companion bubble.
