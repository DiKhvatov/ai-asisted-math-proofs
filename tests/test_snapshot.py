"""Portable checks for the frozen research release; no local logs or Lean needed."""
import json
import unittest
from collections import Counter

from section import (EXTRA, MISSING, OUTCOMES, PANEL, SECTIONS, SNAPSHOT, TECHNICAL,
                     TOPOLOGY_PANEL, VARIANTS, common, load_section, pairs, summarize, table)


class SnapshotTests(unittest.TestCase):
    def test_complete_panel_and_index_join(self):
        for section, (family, count) in SECTIONS.items():
            dataset = "finite1" if family in "PD" else section+"1"
            path = SNAPSHOT.parents[1]/"data"/dataset/"index.jsonl"
            index = {t["task_id"]: t for t in map(json.loads, path.read_text(encoding="utf-8").splitlines())
                     if t["family"] == family}
            self.assertEqual(len(index), count*len(VARIANTS))
            models = PANEL+EXTRA if family in "PD" else PANEL
            if section == "topology":
                models = TOPOLOGY_PANEL
            rows = load_section(section)
            self.assertEqual(Counter((r["model"], r["task_id"]) for r in rows),
                             Counter((model, key) for model in models for key in index))
            for r in rows:
                self.assertEqual(r["dataset"], dataset)
                t = index[r["task_id"]]
                for key in ("base_task_id", "variant", "split", "level"):
                    self.assertEqual(r[key], str(t[key]) if t[key] is not None else "")
                self.assertIn(r["status"], OUTCOMES | MISSING | TECHNICAL)
                self.assertEqual(r["success"], "" if r["status"] in MISSING | TECHNICAL
                                 else "1" if r["status"] == "accepted" else "0")

    def test_cancelled_schedule(self):
        rows = [r for section in ("algebra", "analysis") for r in load_section(section)
                if r["model"] == "mimo-v2.6-flash"]
        self.assertEqual(summarize(rows)[:6], (450, 158, 2, 42, 248, 25))

    def test_topology_panel_and_timeout(self):
        rows = load_section("topology")
        self.assertEqual(summarize(rows)[:6], (450, 0, 0, 1, 449, 70))
        self.assertEqual({row[0] for row in list(table("topology"))[1:]},
                         set(PANEL) - {"mimo-v2.6-flash"})
        self.assertEqual(pairs([r for r in rows if r["model"] == "gemma4-31b"],
                               "shuffled"), (14, 0, 0, "+0.0"))
        self.assertEqual(len(common(rows, TOPOLOGY_PANEL)), 74*6)

    def test_matched_denominators(self):
        rows = common(load_section("analysis"), ["ergo", "gpt-oss-120b"])
        self.assertEqual(Counter(r["model"] for r in rows), {"ergo":184, "gpt-oss-120b":184})
        self.assertEqual(pairs([r for r in load_section("algebra") if r["model"]=="ergo"],
                               "shuffled"), (47, 6, 1, "-10.6"))
