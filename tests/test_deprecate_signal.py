from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "contracts" / "deprecate_signal.py"

sys.modules.pop("genlayer", None)
sys.modules["genlayer"] = importlib.import_module("fake_genlayer")
from fake_genlayer import gl, reset_stub  # noqa: E402

spec = importlib.util.spec_from_file_location("deprecate_signal", CONTRACT_PATH)
module = importlib.util.module_from_spec(spec)
sys.modules["deprecate_signal"] = module
assert spec.loader is not None
spec.loader.exec_module(module)
DeprecateSignal = module.DeprecateSignal
CONSENSUS_PRINCIPLE = module.CONSENSUS_PRINCIPLE

DOCS = "https://docs.python.org/3.13/whatsnew/3.13.html"
TRUE_CLAIM = "Python 3.13 removes many previously deprecated APIs."


def decision_json(verdict: str, **fields: str) -> str:
    return json.dumps({
        "verdict": verdict,
        "source_quote": fields.get("source_quote", "Removed many previously deprecated APIs"),
        "rationale": fields.get("rationale", "The fetched text supports this verdict."),
    })


class DeprecateSignalTests(unittest.TestCase):
    def setUp(self) -> None:
        reset_stub()
        gl.nondet.web.pages = {DOCS: "Python 3.13. Removed many previously deprecated APIs."}
        self.contract = DeprecateSignal()
        self.contract.__init__()

    def test_open_and_adjudicate_stores_consensus(self) -> None:
        self.contract.open_case(TRUE_CLAIM, DOCS)
        gl.nondet.next_prompt_result = decision_json("SUPPORTED")
        self.contract.adjudicate("ds-1")
        record = self.contract.get_case("ds-1")
        self.assertEqual(record["status"], "SETTLED")
        self.assertEqual(record["verdict"], "SUPPORTED")
        self.assertEqual(record["consensus_principle"], CONSENSUS_PRINCIPLE)

    def test_verdict_from_consensus_not_matrix(self) -> None:
        self.contract.open_case(TRUE_CLAIM, DOCS)
        gl.nondet.next_prompt_result = decision_json("CONTRADICTED", rationale="Validators agreed the page conflicts.")
        self.contract.adjudicate("ds-1")
        self.assertEqual(self.contract.get_case("ds-1")["verdict"], "CONTRADICTED")

    def test_rejects_bad_inputs(self) -> None:
        with self.assertRaises(Exception):
            self.contract.open_case(TRUE_CLAIM, "http://docs.python.org/x")
        with self.assertRaises(Exception):
            self.contract.open_case("short", DOCS)


if __name__ == "__main__":
    unittest.main()
