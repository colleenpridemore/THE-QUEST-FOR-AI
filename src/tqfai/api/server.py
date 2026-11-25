"""Minimal JSON HTTP API for web / WebXR / Unity clients (stdlib only).

The service selects OpenCog Hyperon MeTTa automatically when installed and
otherwise uses the deterministic stdlib fallback. Pass ``reasoner="baseline"``
to force dependency-free fallback behavior.
"""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .. import SCENARIO_DIR, __version__
from ..companions import CompanionRegistry
from ..engine import EngineError, NarrativeEngine
from ..reasoning import get_reasoner
from ..scenario import load_all
from ..session import Session

MAX_SESSIONS = 500


class GameService:
    """Transport-agnostic service.

    The HTTP handler is a thin wrapper around this service.
    """

    def __init__(
        self, scenario_dir: str | Path = SCENARIO_DIR, reasoner: str = "auto"
    ):
        self.companions = CompanionRegistry.load()
        self.scenarios = load_all(scenario_dir)
        self.reasoner = get_reasoner(reasoner)
        self.sessions: dict[str, Session] = {}

    def engine_for(self, scenario_id: str) -> NarrativeEngine:
        if scenario_id not in self.scenarios:
            raise EngineError(f"Unknown scenario '{scenario_id}'.")
        return NarrativeEngine(
            self.scenarios[scenario_id], self.companions, self.reasoner
        )

    def create(self, scenario_id: str, companion_id: str) -> dict:
        engine = self.engine_for(scenario_id)
        try:
            session = engine.start(companion_id)
        except KeyError as e:
            raise EngineError(str(e.args[0])) from None
        if len(self.sessions) >= MAX_SESSIONS:
            self.sessions.pop(next(iter(self.sessions)))
        self.sessions[session.id] = session
        return engine.view(session)

    def get(self, session_id: str) -> tuple[NarrativeEngine, Session]:
        session = self.sessions.get(session_id)
        if not session:
            raise EngineError(
                "That session has ended or doesn't exist. Start a new one."
            )
        return self.engine_for(session.scenario_id), session

    def choose(self, session_id: str, choice_id: str) -> dict:
        engine, session = self.get(session_id)
        return engine.choose(session, choice_id)


def make_handler(service: GameService):
    class Handler(BaseHTTPRequestHandler):
        server_version = f"tqfai/{__version__}"

        def _send(self, code: int, payload: dict) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            origin = self.headers.get("Origin")
            local_origins = {
                "http://localhost:4173",
                "http://127.0.0.1:4173",
            }
            codespace_name = os.environ.get("CODESPACE_NAME")
            if codespace_name:
                codespace_origin = (
                    f"https://{codespace_name}-4173.app.github.dev"
                )
                local_origins.add(codespace_origin)
            if origin in local_origins:
                self.send_header("Access-Control-Allow-Origin", origin)
                self.send_header("Access-Control-Allow-Credentials", "true")
                self.send_header("Vary", "Origin")
            else:
                self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            self.send_header(
                "Access-Control-Allow-Methods", "GET, POST, OPTIONS"
            )
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _body(self) -> dict:
            n = int(self.headers.get("Content-Length") or 0)
            return json.loads(self.rfile.read(n) or b"{}") if n else {}

        def do_OPTIONS(self):  # noqa: N802
            self._send(204, {})

        def do_GET(self):  # noqa: N802
            parts = [p for p in self.path.split("?")[0].split("/") if p]
            try:
                if parts == ["health"]:
                    return self._send(
                        200,
                        {
                            "ok": True,
                            "version": __version__,
                            "reasoner": service.reasoner.name,
                        },
                    )
                if parts == ["companions"]:
                    return self._send(
                        200,
                        {
                            "companions": [
                                c.to_dict() for c in service.companions.all()
                            ],
                            "guide": service.companions.guide,
                        },
                    )
                if parts == ["scenarios"]:
                    return self._send(
                        200,
                        {
                            "scenarios": [
                                {
                                    "id": s.id,
                                    "title": s.title,
                                    "summary": s.summary,
                                    "version": s.version,
                                    "audience": s.audience,
                                    "learning_goals": list(s.learning_goals),
                                }
                                for s in service.scenarios.values()
                            ]
                        },
                    )
                if len(parts) == 2 and parts[0] == "sessions":
                    engine, session = service.get(parts[1])
                    return self._send(200, engine.view(session))
                return self._send(404, {"error": "Not found."})
            except EngineError as e:
                return self._send(400, {"error": str(e)})

        def do_POST(self):  # noqa: N802
            parts = [p for p in self.path.split("?")[0].split("/") if p]
            try:
                body = self._body()
                if parts == ["sessions"]:
                    return self._send(
                        201,
                        service.create(
                            body.get("scenario_id", ""),
                            body.get("companion_id", ""),
                        ),
                    )
                if (
                    len(parts) == 3
                    and parts[0] == "sessions"
                    and parts[2] == "choose"
                ):
                    return self._send(
                        200,
                        service.choose(parts[1], body.get("choice_id", "")),
                    )
                return self._send(404, {"error": "Not found."})
            except json.JSONDecodeError:
                return self._send(400, {"error": "Body must be JSON."})
            except EngineError as e:
                return self._send(400, {"error": str(e)})

        def log_message(self, fmt, *args):
            pass

    return Handler


def serve(
    host: str = "127.0.0.1", port: int = 8787, reasoner: str = "auto"
) -> None:
    service = GameService(reasoner=reasoner)
    httpd = ThreadingHTTPServer((host, port), make_handler(service))
    print(
        f"TQFAI API on http://{host}:{port}  "
        f"({len(service.scenarios)} scenario(s), "
        f"reasoner={service.reasoner.name})"
    )
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
