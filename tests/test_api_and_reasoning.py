import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tqfai.api import GameService, make_handler  # noqa: E402
from tqfai.cli import main as cli_main  # noqa: E402


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(GameService()))
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def call(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_full_session_over_http(self):
        self.assertEqual(self.call("GET", "/health")[0], 200)
        self.assertEqual(len(self.call("GET", "/companions")[1]["companions"]), 4)
        code, v = self.call("POST", "/sessions", {"scenario_id": "s01_the_lagging_teammate", "companion_id": "ClassClown"})
        self.assertEqual(code, 201)
        sid = v["session_id"]
        for cid in ["c_speak_up", "c_hear_rook", "c_check_in"]:
            code, v = self.call("POST", f"/sessions/{sid}/choose", {"choice_id": cid})
            self.assertEqual(code, 200, v)
        self.assertEqual(v["ending"]["id"], "e_mycelial")
        self.assertEqual(self.call("GET", f"/sessions/{sid}")[1]["finished"], True)

    def test_cors_preflight_allows_api_methods(self):
        req = urllib.request.Request(
            self.base + "/health",
            method="OPTIONS",
            headers={
                "Origin": f"https://{os.environ['CODESPACE_NAME']}-4173.app.github.dev"
                if "CODESPACE_NAME" in os.environ
                else "http://127.0.0.1:4173",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "content-type",
            },
        )
        with urllib.request.urlopen(req) as response:
            self.assertEqual(response.status, 204)
            self.assertEqual(response.headers["Access-Control-Allow-Methods"], "GET, POST, OPTIONS")
            self.assertEqual(response.headers["Access-Control-Allow-Credentials"], "true")
            self.assertEqual(
                response.headers["Access-Control-Allow-Origin"],
                req.get_header("Origin"),
            )

    def test_cors_does_not_allow_credentials_for_other_origins(self):
        req = urllib.request.Request(
            self.base + "/health",
            method="OPTIONS",
            headers={"Origin": "https://example.app.github.dev"},
        )
        with urllib.request.urlopen(req) as response:
            self.assertEqual(response.headers["Access-Control-Allow-Origin"], "*")
            self.assertIsNone(response.headers.get("Access-Control-Allow-Credentials"))

    def test_errors_are_400_with_message(self):
        code, v = self.call("POST", "/sessions", {"scenario_id": "nope", "companion_id": "Protector"})
        self.assertEqual(code, 400)
        self.assertIn("error", v)
        code, v = self.call("POST", "/sessions", {"scenario_id": "s01_the_lagging_teammate", "companion_id": "Dragon"})
        self.assertEqual(code, 400)
        self.assertEqual(self.call("GET", "/sessions/doesnotexist")[0], 400)


class CliAndReasoning(unittest.TestCase):
    def test_validate_command_passes(self):
        self.assertEqual(cli_main(["validate"]), 0)

    def test_eval_command_runs(self):
        self.assertEqual(cli_main(["eval"]), 0)

    def test_baseline_matches_all_eval_cases(self):
        from tqfai import SCENARIO_DIR
        from tqfai.companions import CompanionRegistry
        from tqfai.reasoning import RulesBaseline
        from tqfai.scenario import load_all

        comps, scs, r = CompanionRegistry.load(), load_all(SCENARIO_DIR), RulesBaseline()
        cases = json.loads((ROOT / "tests" / "eval_cases.json").read_text())["cases"]
        for c in cases:
            sc = scs[c["scenario_id"]]
            scene = sc.scenes[c["scene_id"]]
            ch = next(x for x in scene.choices if x.id == c["choice_id"])
            out = r.interpret(scene, ch, {}, comps.get(c["companion_id"]))
            self.assertTrue(set(c["expect_perspectives"]) <= set(out.perspectives), c)
            self.assertEqual(out.uncertain, c["expect_uncertain"], c)
            self.assertNotIn("score", out.companion_note.lower())


if __name__ == "__main__":
    unittest.main()
