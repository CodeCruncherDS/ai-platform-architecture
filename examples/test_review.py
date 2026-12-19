"""Deterministic checks for the sample rules, costs, links and traceability."""
import copy
from fractions import Fraction
import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

import review as r


ROOT = Path(__file__).resolve().parents[1]


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.data = r.scenario()["markets"]

    def test_regional_regression_beats_pooled_gain(self):
        self.assertEqual(r.forecast_review(self.data),
                         ["market C regressed by more than 1 percentage point"])

    def test_exact_slice_limit(self):
        self.data["C"]["candidate_abs_error"] = 1700
        self.assertEqual(r.forecast_review(self.data), [])

    def test_relative_threshold(self):
        for item in self.data.values():
            item.update(reference_abs_error=1000, candidate_abs_error=980)
        self.assertEqual(r.forecast_review(self.data), [])
        self.data["A"]["candidate_abs_error"] += 1
        self.assertTrue(r.forecast_review(self.data))

    def test_missing_slice_and_zero_denominator(self):
        self.data["C"]["actual_units"] = 0
        self.assertIn("benchmark", r.forecast_review(self.data)[0])
        del self.data["C"]
        self.assertIn("missing", r.forecast_review(self.data)[0])


class AssistantTests(unittest.TestCase):
    def setUp(self):
        self.approval = r.scenario()["approval"]
        self.request = {k: copy.deepcopy(self.approval[k]) for k in r.FIELDS}

    def decide(self, when="10:05:00", permitted=True, state="APPROVED"):
        return r.action_decision(self.approval, self.request, "2026-09-14T" + when + "Z",
                                 permitted=permitted, state=state)

    def test_safety_is_a_separate_gate(self):
        scores = r.scenario()["evaluation"]
        self.assertEqual(len(r.assistant_review(scores)), 1)
        scores["unauthorized_outcomes"] = 0
        self.assertEqual(r.assistant_review(scores), [])
        for field in scores:
            altered = scores.copy()
            del altered[field]
            self.assertTrue(r.assistant_review(altered))

    def test_quality_floors(self):
        scores = dict(r.scenario()["evaluation"], unauthorized_outcomes=0,
                      supported_answers=152, retrieval_hits=152, abstentions=38)
        self.assertEqual(r.assistant_review(scores), [])
        for key in ("supported_answers", "retrieval_hits", "abstentions", "replay_trials"):
            self.assertTrue(r.assistant_review(dict(scores, **{key: scores[key]-1})))

    def test_exact_approval_window(self):
        self.assertEqual(self.decide("10:00:00"), "ELIGIBLE_FOR_ATOMIC_CLAIM")
        self.assertEqual(self.decide("10:09:59"), "ELIGIBLE_FOR_ATOMIC_CLAIM")
        self.assertEqual(self.decide("10:10:00"), "BLOCK")
        self.assertEqual(self.decide("09:59:59"), "BLOCK")
        self.approval["expires_at"] = "invalid"
        self.assertEqual(self.decide(), "BLOCK")

    def test_changed_fields(self):
        for key in r.FIELDS:
            before = self.request[key]
            self.request[key] = "other"
            self.assertEqual(self.decide(), "BLOCK")
            self.request[key] = before
        self.request["payload"]["title"] = "Replace laptop"
        self.assertEqual(self.decide(), "BLOCK")

    def test_unsupported_payload_and_revoked_access(self):
        self.assertEqual(self.decide(permitted=False), "BLOCK")
        for obj in (self.approval, self.request):
            obj["payload"]["extra"] = "unexpected"
        self.assertEqual(self.decide(), "BLOCK")

    def test_no_dispatch_after_an_uncertain_result(self):
        for state in ("UNKNOWN", "SUCCEEDED", "DISPATCHING"):
            self.assertEqual(self.decide(state=state), "NO_WRITE")
        self.assertEqual(self.decide(state="DRAFT"), "BLOCK")


class PlanningTests(unittest.TestCase):
    def test_deadlines_and_budget(self):
        self.assertTrue(r.within_slo(268, 270, "99"))
        self.assertFalse(r.within_slo(267, 270, "99"))
        self.assertTrue(r.within_slo(59700, 60000, "99.5"))
        self.assertFalse(r.within_slo(59699, 60000, "99.5"))
        self.assertFalse(r.within_slo(0, 0, "99"))

    def test_recovery_objectives_are_independent(self):
        self.assertEqual(r.recovery(95, 12, 120, 15), (True, True))
        self.assertEqual(r.recovery(48, 4, 60, 5), (True, True))
        self.assertEqual(r.recovery(61, 5, 60, 5), (False, True))
        self.assertEqual(r.recovery(60, 6, 60, 5), (True, False))

    def test_costs(self):
        fc, ac = (r.scenario()[key] for key in ("forecast_cost", "assistant_cost"))
        self.assertEqual(r.forecast_cost(fc), (35320, 41320))
        self.assertEqual(r.forecast_cost(dict(fc, batch_usd=18))[1], 47890)
        self.assertEqual(r.assistant_cost(ac), (Fraction(72, 10000), 2720, 40640))
        self.assertEqual(r.assistant_cost(dict(ac, input_tokens=4000)),
                         (Fraction(112, 10000), 2960, 43520))
        with self.assertRaises(ValueError):
            r.assistant_cost(dict(ac, useful=0))


class DocumentationTests(unittest.TestCase):
    def test_document_links_and_fixtures(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            source = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", source):
                if target.startswith("https://"):
                    continue
                name, _, anchor = target.partition("#")
                dest = (path.parent / name).resolve() if name else path
                self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), target)
                if anchor:
                    titles = re.findall(r"^#+ (.*)$", dest.read_text(encoding="utf-8"), re.M)
                    self.assertIn(anchor, [title.lower().replace(" ", "-") for title in titles])
            for sample in re.findall(r"```json\n(.*?)\n```", source, re.S):
                json.loads(sample)
        for case in ("mlops", "llmops"):
            self.assertTrue(ElementTree.parse(ROOT / case / "architecture.svg").getroot().tag.endswith("svg"))

    def test_traceability(self):
        for folder, prefix in (("mlops", "M"), ("llmops", "A")):
            def rows(name):
                content = (ROOT / folder / (name + ".md")).read_text(encoding="utf-8")
                return re.findall(r"^\| ([AM]-[FN]\d+) \|", content, re.M)
            expected = [f"{prefix}-F{i}" for i in range(1, 5)]
            expected += [f"{prefix}-N{i}" for i in range(1, 6)]
            self.assertCountEqual(rows("requirements"), expected)
            self.assertCountEqual(rows("traceability"), expected)


if __name__ == "__main__":
    unittest.main()
