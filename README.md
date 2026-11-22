# The Quest for AI (TQFAI)

**The Quest for AI is a cooperative narrative RPG and scenario simulator about people and AI companions working through difficult choices together.** Players explore interpersonal conflicts and ethical dilemmas, make choices, and see how those choices affect the shared story world. The project aims to make AI interaction more collaborative, reflective, and empathetic—not just transactional.

This repository contains the playable scenario engine, companion system, reasoning interface, and a reference web client. The current build is a foundation for expanding the story and evaluating optional symbolic reasoning; it is not a production AI system or a persistent-memory platform.

## What the project does

- Presents authored scenarios with meaningful choices and multiple possible outcomes.
- Pairs the player with an AI companion whose dialogue supports reflection rather than grading or lecturing.
- Tracks fictional world state such as connection and tension. These are story mechanics, not scores of a player's character or morality.
- Provides a deterministic baseline reasoner, with an optional MeTTa integration under development.
- Offers terminal play and a JSON API that a browser or future Web/VR client can use.

## Current status

The foundation and first scenario are playable end to end. Scenario content, companion definitions, the engine, API, tests, and CI are in place. The project roadmap and open workstreams describe what is planned next; proposed or experimental capabilities should not be read as shipped features.

## Suggested tasks for collaborators

 * Draft comprehensive dialogue trees
 * Create detailed character backstory and personality profiles
 * Design UI mockups for empathy check ins
 * Outline narrative branching scenarios
 * Playtest initial scene flows

## Quick start

Requires Python 3.10 or later. The core engine uses the Python standard library.

```bash
pip install -e .
python -m tqfai validate             # validate scenario files
python -m tqfai play                 # play the first scenario in the terminal
python -m tqfai serve                # start the JSON API on port 8787
python -m unittest discover -s tests # run the test suite
```

Open `web/index.html` to try the reference browser client while the API is running.

## Repository map

| Path | Purpose |
|---|---|
| `content/scenarios/` | Scenario data: scenes, choices, and endings ([format](./docs/SCENARIO_FORMAT.md)) |
| `content/companions.json` | Companion archetypes and their configuration |
| `src/tqfai/` | Engine, scenario loading and validation, companions, reasoning, sessions, CLI, and API |
| `src/logic/` | MeTTa rule files for the optional reasoner |
| `web/` | Reference browser client |
| `tests/` | Unit tests and reasoner evaluation cases |
| `safety/` | Content and child-safety review materials |
| `docs/` | [Architecture](./docs/ARCHITECTURE.md), [API](./docs/API.md), [roadmap](./ROADMAP.md), and [workstreams](./docs/WORKSTREAMS.md) |

## Technical approach

The engine loads scenarios and companion data, then uses a transparent baseline reasoner by default. MeTTa is an optional area of research and should only be adopted when evaluation shows that it improves on the baseline. Sessions are currently in-memory; persistent memory is out of scope unless and until it passes the project's review gates. See [Architecture](./docs/ARCHITECTURE.md) for design details.

## Team and collaboration

- **Project lead:** Colleen Pridemore
- **Collaborator:** Jason Parser
- **Collaborator:** David Ring — Ethical AI alignment · Solidity Specialist
- **Advisor:** Khellar Crawford — sNET Senior Developer
- **AI development assistants:** GitHub Copilot and Gemini 3.5

We welcome contributions to scenario writing, companion dialogue, reasoning, the web client, visual design, and safety review. See [Team Workstreams](./docs/WORKSTREAMS.md) for current opportunities and [Collaboration Guide](./docs/COLLABORATION.md) for contribution practices.

## Project documents

- [Roadmap](./ROADMAP.md)
- [Architecture](./docs/ARCHITECTURE.md)
- [API reference](./docs/API.md)
- [Scenario format](./docs/SCENARIO_FORMAT.md)
- [Team workstreams](./docs/WORKSTREAMS.md)
- [Collaboration guide](./docs/COLLABORATION.md)
