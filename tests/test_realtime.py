"""The guide reviews tasks once, without changing their domain or fieldwork status."""

import base64
from collections import Counter
from copy import deepcopy
import hashlib
import json
import re
import unittest
from urllib.parse import urlsplit

from tools import build_site, catalog, realtime, render


class RealtimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = render.load()
        cls.videos = render.load_videos(cls.records)
        cls.spec = catalog.read_json(render.ROOT / "data/realtime.json")
        cls.guide = render.realtime_guide(cls.records, cls.videos)
        cls.entries = [e for g in cls.guide["groups"].values() for e in g["entries"]]
        cls.data = build_site.data(cls.records, cls.videos, cls.guide)

    def validate(self, spec):
        return realtime.review(spec, self.records, self.videos, render.FOLLOWUPS, render.watch, render.GUIDES)

    def test_cross_domain_matches_preserve_evidence_and_exclude_controls(self):
        cards = {item["id"]: item for item in self.data["cases"]}
        self.assertEqual(tuple(self.guide["groups"]), realtime.SKILLS)
        self.assertEqual(len({e["id"] for e in self.entries}), len(self.entries))
        matches = [e for e in self.entries if not e.get("comparison")]
        self.assertEqual(self.data["collections"]["realtime"], [e["id"] for e in matches])
        self.assertEqual(self.data["collections"]["live"], list(render.REALTIME))
        self.assertIn("SD-1041", self.guide["matches"])
        self.assertNotIn("SD-1042", self.guide["matches"])
        self.assertTrue(any(cards[r["id"]]["category"] != "live" for r in matches))
        for row in self.entries:
            code = row["id"]
            self.assertEqual(row["source"], cards[code]["source"])
            self.assertEqual(row.get("field"), cards[code].get("field"))
            self.assertEqual(row["track"], cards[code]["track"])
            self.assertNotEqual(row["track"], "archive")
            if "cue" in row and not row.get("comparison"):
                self.assertEqual(self.data["cues"]["realtime"][code],
                                 {"start": row["cue"], "watch": row["watch"]})
        rows = {e["id"]: e for e in self.entries}
        self.assertEqual(rows["SD-700"]["basis"], "account")
        self.assertTrue(rows["SD-1069"]["sample"])
        self.assertEqual(rows["SD-1069"]["track"], "demo")
        self.assertNotIn("cue", rows["SD-636"])
        self.assertEqual(urlsplit(rows["SD-636"]["reference"][2]).hostname, "x.com")
        self.assertIn("/dee_bosa/status/", rows["SD-696"]["watch"])
        self.assertEqual(urlsplit(rows["SD-696"]["source"]["url"]).hostname, "finance.yahoo.com")

    def test_walkthroughs_link_to_their_own_recording_and_its_clock(self):
        ranges = realtime.chapter_ranges(self.videos)
        for code, item in self.guide["walkthroughs"].items():
            members = self.guide["groups"][item["skill"]]["entries"]
            self.assertIn(code, [row["id"] for row in members])
            parent, start, end = ranges[code]
            url = render.video_url(parent, self.records, self.videos)
            for second, en, zh, link in item["steps"]:
                self.assertTrue(start <= second < end)
                self.assertIn([second, en, zh], render.GUIDES[code]["steps"])
                self.assertEqual(link, render.watch(url, second))

    def test_x_filter_uses_recordings_and_keeps_each_task_once(self):
        rows = {row["id"]: row for row in self.entries}
        for code, row in rows.items():
            primary = urlsplit(row.get("watch", "")).hostname == "x.com"
            self.assertEqual(bool(row.get("xVideo")), primary or "xclip" in row, code)
        self.assertTrue(any(r["source"]["platform"] == "X" and not r.get("xVideo") for r in self.entries))
        alternate = deepcopy(self.spec)
        control = next(e for g in alternate["groups"].values() for e in g["entries"] if e["id"] == "SD-636")
        control["xclip"] = {"label": ["Preview", "预览"], "url": rows["SD-636"]["reference"][2],
                            "cue": 40, "seconds": 69}
        checked = self.validate(alternate)
        items = [r for group in checked["groups"].values() for r in group["entries"] if r["id"] == "SD-636"]
        self.assertEqual(len(items), 1)
        self.assertTrue(items[0]["xVideo"])
        self.assertNotIn("cue", items[0])
        self.assertIn("youtube.com", items[0]["watch"])
        for cn in (False, True):
            page = render.realtime_index(self.guide, cn)
            self.assertIn("&medium=x", page)
            self.assertIn("&skill=focus", page)
            for row in rows.values():
                if "xclip" in row:
                    clip = row["xclip"]
                    self.assertIn(f"{clip['label'][cn]} · X {render.length(clip['cue'])}]({clip['url']})", page)

    def test_alternate_x_clip_has_its_own_clock_and_url(self):
        for patch in ({"url": "https://x.com/not-a-video"}, {"url": "https://x.com/a/status/1?x=y"},
                      {"url": "javascript:alert(1)"}, {"url": None}, {"cue": -1}, {"cue": False},
                      {"seconds": True}, {"cue": 5, "seconds": 5}, {"label": ["No translation"]},
                      {"steps": [[5, "Later", "后"], [3, "Early", "早"]]},
                      {"steps": [[4, "OK", "对"], [69, "Late", "晚"]]},
                      {"steps": [[4, "Missing", ""], [6, "OK", "好"]]}, {"steps": []},
                      {"extra": True}, {"url": "https://x.com/another/status/2132623111292145728"}):
            spec = deepcopy(self.spec)
            row = next(e for e in spec["groups"]["memory"]["entries"] if e["id"] == "SD-001")
            row["xclip"] = {"label": ["Another angle", "另一机位"], "cue": 4, "seconds": 69,
                            "url": "https://x.com/example/status/123456789", **patch}
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.validate(spec)

    def test_invalid_review_is_rejected(self):
        for patch in ({"id": "SD-9999999"}, {"id": "SD-368"}, {"track": "field"},
                      {"comparison": False}, {"basis": "maybe"}, {"cue": True}, {"cue": -1},
                      {"cue": 100000}, {"note": ["OK", ""]}, {"note": ["<script>", "中文"]}):
            spec = deepcopy(self.spec)
            spec["groups"]["monitor"]["entries"][0].update(patch)
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.validate(spec)
        spec = deepcopy(self.spec)
        spec["groups"]["change"]["entries"].append(spec["groups"]["monitor"]["entries"][0])
        with self.assertRaisesRegex(ValueError, "Repeated"):
            self.validate(spec)
        spec = deepcopy(self.spec)
        spec["groups"].pop("together")
        with self.assertRaises(ValueError):
            self.validate(spec)
        spec = deepcopy(self.spec)
        spec["walkthroughs"][0]["id"] = "SD-700"
        with self.assertRaisesRegex(ValueError, "walkthrough"):
            self.validate(spec)

    def test_walkthroughs_explain_every_skill_in_both_languages(self):
        spec = deepcopy(self.spec)
        spec["walkthroughs"][0]["lesson"][1] = ""
        with self.assertRaisesRegex(ValueError, "lesson"):
            self.validate(spec)
        spec = deepcopy(self.spec)
        spec["walkthroughs"] = [s for s in spec["walkthroughs"]
                                if self.guide["walkthroughs"][s["id"]]["skill"] != "memory"]
        with self.assertRaisesRegex(ValueError, "per skill"):
            self.validate(spec)
        for cn in (False, True):
            page = render.realtime_index(self.guide, cn)
            for story in self.guide["walkthroughs"].values():
                self.assertIn(story["lesson"][cn], page)

    def test_chapter_boundary_and_missing_cue(self):
        spec = deepcopy(self.spec)
        row = next(e for e in spec["groups"]["change"]["entries"] if e["id"] == "SD-1077")
        _, start, end = realtime.chapter_ranges(self.videos)[row["id"]]
        for invalid in (start - 1, end):
            row["cue"] = invalid
            with self.assertRaisesRegex(ValueError, "outside chapter"):
                self.validate(spec)
        row.pop("cue")
        with self.assertRaisesRegex(ValueError, "Missing recording cue"):
            self.validate(spec)

    def test_bilingual_pages_and_browser_share_the_same_evidence(self):
        for cn in (False, True):
            page = render.realtime_index(self.guide, cn)
            for key, group in self.guide["groups"].items():
                self.assertIn(f'<a name="{key}"></a>', page)
                self.assertIn(group["finding"][cn], page)
                for row in group["entries"]:
                    self.assertIn(row["note"][cn], page)
                    self.assertIn(render.note_link(row["id"], cn), page)
                    self.assertIn(row["source"]["url"], page)
        page = build_site.build_realtime(self.guide)
        self.assertNotIn("<!--", page)
        self.assertNotIn("<script src=", page)
        self.assertEqual(page.count("</script>"), 2)
        script, = re.findall(r"<script>(.*?)</script>", page, re.S)
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.assertIn(f"script-src 'sha256-{digest}'", page)
        dataset = json.loads(re.search(r'id="dataset">([^<]+)</script>', page)[1])
        self.assertEqual(dataset["matches"], self.guide["matches"])
        self.assertEqual(Counter(x["id"] for g in dataset["groups"].values() for x in g["entries"]),
                         Counter(x["id"] for x in self.entries))


if __name__ == "__main__":
    unittest.main()
