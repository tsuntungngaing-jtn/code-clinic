import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from clinic_mbt import plan

class MbtTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "examples/mbt-model.json").read_text(encoding="utf-8"))

    def test_candidates_cover_edges_and_adjacent_pairs(self):
        result = plan(self.model)
        self.assertEqual(result["status"], "CANDIDATES_GENERATED")
        self.assertEqual(result["execution"], "NOT_RUN")
        self.assertEqual(set(result["planned_edges"]), {t["id"] for t in self.model["transitions"]})
        objectives = {o for c in result["candidates"] for o in c["objectives"]}
        expected = {"pair:"+a["id"]+"/"+b["id"] for a in self.model["transitions"] for b in self.model["transitions"] if a["to"] == b["from"]}
        self.assertEqual({o for o in objectives if o.startswith("pair:")}, expected)
        self.assertIn("journey:recovery", objectives)
        self.assertEqual(result, plan(copy.deepcopy(self.model)))

    def test_missing_mapping_and_unreachable_requirement(self):
        self.model["transitions"][0]["binding"] = None
        self.model["states"] += ["ORPHAN"]
        self.model["requirements"] += ["R-orphan"]
        result = plan(self.model)
        self.assertEqual(result["status"], "MODEL_GAPS")
        self.assertEqual(result["unmapped_edges"], ["start"])
        self.assertEqual(result["unreachable_states"], ["ORPHAN"])
        self.assertEqual(result["uncovered_requirements"], ["R-orphan"])
        self.assertEqual(result["execution"], "NOT_RUN")

    def test_unreachable_edge_not_credited(self):
        self.model["states"] += ["ORPHAN"]
        t = copy.deepcopy(self.model["transitions"][0])
        t.update(id="orphan", **{"from":"ORPHAN"})
        self.model["transitions"].append(t)
        result = plan(self.model)
        self.assertEqual(result["unreachable_edges"], ["orphan"])
        self.assertNotIn("orphan", result["planned_edges"])

    def test_reject_invalid_journey(self):
        self.model["journeys"][0]["steps"] = ["start", "deny"]
        with self.assertRaisesRegex(ValueError, "discontinuous"):
            plan(self.model)

    def test_reject_duplicate_id(self):
        self.model["transitions"].append(copy.deepcopy(self.model["transitions"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            plan(self.model)

    def test_reject_partial_binding(self):
        self.model["transitions"][0]["binding"].pop("observer")
        with self.assertRaisesRegex(ValueError, "binding"):
            plan(self.model)

    def test_require_named_journey(self):
        self.model["journeys"] = []
        with self.assertRaisesRegex(ValueError, "mandatory"):
            plan(self.model)

    def test_model_digest_changes(self):
        original = plan(self.model)["model_sha256"]
        self.model["transitions"][0]["oracle"] = "different observable"
        self.assertNotEqual(original, plan(self.model)["model_sha256"])
