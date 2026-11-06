# Team Workstreams — BGI Hackathon

The foundation (scenario format, engine, companion registry, reasoner interface,
JSON API, tests, CI) is in place and **Scene 1 is playable end-to-end**. Each
workstream below can now be built in parallel without blocking the others,
because every part talks through a fixed contract.

**How to claim one:** put your name in the *Owner* column via PR, create a branch
named as shown, and open a draft PR early. Keep PRs small.

| # | Workstream | Owner | Branch | Contract you build against |
|---|---|---|---|---|
| 1 | Narrative engine, scenario format, API, CI *(foundation)* | **Jason Parser** ✅ | `feature/foundation-scaffold` | — |
| 2 | Scenario writing: Scenes 2 & 3 | _open_ | `narrative/scene-2`, `narrative/scene-3` | [`SCENARIO_FORMAT.md`](SCENARIO_FORMAT.md) |
| 3 | Companion personalities & dialogue | _open_ | `narrative/companions` | `content/companions.json`, `companion_lines` |
| 4 | MeTTa / AtomSpace reasoner PoC + evaluation | _open_ | `feature/metta-reasoner` | `src/tqfai/reasoning/base.py`, `tests/eval_cases.json` |
| 5 | Web / VR client (WebXR or Unity) | _open_ | `client/web-vr` | [`API.md`](API.md), `web/index.html` reference |
| 6 | Art, audio & mycelial visual direction | _open_ | `art/visual-direction` | `background` keys in scenarios (see below) |
| 7 | Child safety, privacy, playtest & pitch | _open_ | `safety/review` | [`safety/CONTENT_REVIEW_CHECKLIST.md`](../safety/CONTENT_REVIEW_CHECKLIST.md) |

Colleen (Project Lead) owns narrative direction and final sign-off on scenario content.

---

## 2. Scenario writing (Scenes 2 & 3)
ROADMAP milestone 2 asks for three reviewed scenarios. Scene 1 covers online
squad conflict. Suggested next themes for pre-teens in social gaming:
- **Scene 2 – "The Shared Loot"**: dividing a rare drop fairly (shared-resource allocation; *Law of Distribution*).
- **Scene 3 – "The Stranger's Friend Request"**: an unknown player gets pushy (boundaries, telling a trusted adult; *Power of Attorney Protocol*).

Done when: `python -m tqfai validate` passes, all endings reachable (tests do this automatically),
and the safety checklist is signed off.

## 3. Companion personalities & dialogue
- Write `companion_lines` for all four archetypes in every scene (currently `default` + a few).
- Tune `greeting` / `question_style` in `content/companions.json`.
- Optionally extend `REFLECTIONS` / `OPENERS` in `src/tqfai/reasoning/rules_baseline.py`.
Rule: companions reflect and ask; they never grade or lecture.

## 4. MeTTa reasoner (decision gate)
- Implement `MettaReasoner.interpret` in `src/tqfai/reasoning/metta_adapter.py` with `hyperon` (`pip install -e .[metta]`).
- Encode perspectives from scenario JSON as atoms; reuse `src/logic/*.metta`.
- Grow `tests/eval_cases.json`, then run `python -m tqfai eval`.
- Write up correctness / latency / explainability vs the baseline (ROADMAP milestone 3).
Engine must keep working with `--reasoner baseline`.

## 5. Web / VR client
- Start from `web/index.html` (plain JS, already talks to the API).
- Target: WebXR (three.js / A-Frame) so it runs on Quest browsers with no install, or Unity calling the same HTTP API.
- Render `scene.text`, `scene.companion_line`, `choices`, `state.entropy` (e.g. glitch intensity), `state.connection` (root glow), and `ending.reflection_questions`.
- Never ask the player for a name, age or any free text.

## 6. Art, audio & visual direction
Scenario `background` keys currently used: `orchard_dusk`, `orchard_glitching`,
`orchard_glowing`, `the_shade`. Deliver one asset set per key (bioluminescent
palette, Wise Owl guide), plus an entropy→glitch and connection→glow mapping
for the client team. Keep a `docs/ART_DIRECTION.md`.

## 7. Safety, privacy, playtest & pitch
- Run the content checklist on every scenario PR.
- Draft the consent / adult-oversight note for playtests (ROADMAP milestone 0).
- Run 3–5 short playtests; record observations, not personal data.
- Own the demo script and submission video for the hackathon.
