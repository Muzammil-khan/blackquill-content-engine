"""Run from the plugin folder: python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/content-engine/scripts"))
import bq  # noqa: E402

GOOD = {"scores": {"brand_voice": 0.9, "clarity": 0.9, "seo_alignment": None}, "issues": []}


class Check(unittest.TestCase):
    def test_clean_draft_passes(self):
        self.assertTrue(bq.check("Plain text.", {}, qa=GOOD)["passed"])

    def test_banned_phrase_blocks_despite_good_scores(self):
        self.assertFalse(bq.check("We bring Synergy.", {"banned_phrases": ["synergy"]}, qa=GOOD)["passed"])

    def test_phrases_match_whole_words_and_curly_quotes(self):
        self.assertTrue(bq.check("She said it again.", {"banned_phrases": ["AI"]})["passed"])
        self.assertFalse(bq.check("Don\u2019t miss\nout!", {"banned_phrases": ["don't miss out"]})["passed"])

    def test_hallucinated_claim_blocks_and_unverified_only_warns(self):
        claim = {"claim": "Used by NASA", "status": "hallucinated"}
        self.assertFalse(bq.check("x", {}, facts={"claims": [claim]})["passed"])
        report = bq.check("x", {}, facts={"claims": [{**claim, "status": "unverified"}]})
        self.assertTrue(report["passed"] and report["warnings"])

    def test_threshold_rises_with_compliance_sensitivity(self):
        qa = {"scores": {"clarity": 0.78}}
        self.assertTrue(bq.check("x", {}, qa=qa)["passed"])
        for level in ("medium", "custom", "high"):
            self.assertFalse(bq.check("x", {"compliance_sensitivity": level}, qa=qa)["passed"])

    def test_critical_issue_and_missing_pillars_block(self):
        self.assertFalse(bq.check("x", {}, qa={**GOOD, "issues": [{"severity": "critical", "issue": "No"}]})["passed"])
        self.assertFalse(bq.check("x", {}, qa={"scores": {"clarity": 1, "brand_voice": 1, "pillar_coverage": 0.4}})["passed"])

    def test_x_limits_apply_per_post(self):
        self.assertFalse(bq.check("a" * 281, {}, content_type="twitter_post")["passed"])
        self.assertTrue(bq.check("1/ " + "a" * 270 + "\n2/ " + "b" * 270, {}, content_type="twitter_thread")["passed"])
        self.assertFalse(bq.check("1/ ok\n2/ " + "b" * 280, {}, content_type="twitter_thread")["passed"])

    def test_empty_qa_report_is_an_error_not_a_pass(self):
        with self.assertRaises(ValueError):
            bq.check("x", {}, qa={})


class Data(unittest.TestCase):
    def test_voice_covers_the_whole_scale(self):
        for value in (None, -1, 0, 0.2, 0.5, 1, 2):
            self.assertIn("FORMALITY", bq.compile_voice({"tone_formal": value})[0])
        self.assertIn("(casual)", bq.compile_voice({"tone_formal": 0})[0])
        self.assertIn("(formal)", bq.compile_voice({"tone_formal": 1})[0])

    def test_channel_weight_breaks_ties(self):
        same = {"scores": {"specificity": 0.8}}
        ranked = bq.rank_headlines([{**same, "type": "story"}, {**same, "type": "statistic"}], "linkedin_post")
        self.assertEqual([v["type"] for v in ranked], ["statistic", "story"])

    def test_every_playbook_is_complete(self):
        books = bq.playbooks()
        self.assertEqual(len(books), 15)
        for name, book in books.items():
            for field in ("draft_format", "beats", "formatting_rules", "unit"):
                self.assertTrue(book[field], f"{name}.{field}")


if __name__ == "__main__":
    unittest.main()
