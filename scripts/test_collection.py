"""公開データ・生成物・リンクの検査。"""
import copy
import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

import check_overview
import sync_collection
from ledger_config import OVERVIEW, RELATED, SOURCES

ROOT = check_overview.ROOT


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.data = sync_collection.load()

    def test_master_and_outputs(self):
        self.assertEqual(check_overview.check(self.data[0]), [])
        self.assertFalse(sync_collection.sync(ROOT, self.data))

    def test_apply_then_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self.assertTrue(sync_collection.sync(base, self.data))
            self.assertFalse(sync_collection.sync(base, self.data, apply=True))
            self.assertFalse(sync_collection.sync(base, self.data))

    def test_archived_grade(self):
        items = copy.deepcopy(self.data[0])
        next(i for i in items if i["isDIP"])["Rarity"] = "Archived(XU)"
        self.assertEqual(check_overview.check(items), [])

    def test_bad_rows_are_rejected(self):
        for field, value in [("PartNumber", "74189"), ("PartNumber", "CD4066"), ("isDIP", None), ("Category", "99_x"), ("Pins", 7), ("Rarity", "Common")]:
            items = copy.deepcopy(self.data[0])
            row = next(i for i in items if i["isDIP"])
            row[field] = value
            self.assertTrue(check_overview.check(items), (field, value))

    def test_lifecycle(self):
        good = {"Status": "生産終了", "Target": "X1", "Evidence": [{"Date": "2026-01-01", "Document": "通知", "Note": "終了", "Url": "https://example.com"}]}
        self.assertEqual(check_overview.lifecycle("X1", good), [])
        for bad in ({"Status": "終了"}, {"Target": ""}, {"Evidence": []}, {"Evidence": [{**good["Evidence"][0], "Date": "昨年"}]}):
            self.assertTrue(check_overview.lifecycle("X1", {**good, **bad}), bad)

    def test_rarity_evidence(self):
        rows = (ROOT / "docs/rarity.md").read_text(encoding="utf-8").splitlines()
        for item in self.data[0]:
            found = [row for row in rows if row.startswith(f"| {item['PartNumber']} |")]
            self.assertEqual(len(found), int(bool(item["Rarity"])), item["PartNumber"])
            self.assertTrue(all(f"| {item['Rarity']} |" in row for row in found), item["PartNumber"])

    def test_verified_needs_source(self):
        records = json.loads((ROOT / SOURCES).read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            sync_collection.validate(self.data[0], records[1:])

    def test_private_words(self):
        self.assertTrue(check_overview.PRIVATE.search("在庫あり"))
        self.assertTrue(check_overview.PRIVATE.search("1,200円"))
        for path in (OVERVIEW, SOURCES, RELATED):
            self.assertIsNone(check_overview.PRIVATE.search((ROOT / path).read_text(encoding="utf-8")), path)

    def test_crossref(self):
        item = self.data[0][0]
        other = [{**item, "Verified": True, "Units": item["Units"] + 1}]
        self.assertEqual(len(check_overview.crossref([item], other, [{"Shared": [item["PartNumber"]]}])), 1)
        self.assertEqual(len(check_overview.crossref([item], [item], [{"Shared": []}])), 1)

    def test_relative_links(self):
        if not (ROOT / "structures/README.md").exists():
            self.skipTest("structures/ を取得していない（git submodule update --init）")
        skip = {"structures", "getstarting", ".git", ".temp", ".private"}
        for page in ROOT.rglob("*.md"):
            if skip & set(page.relative_to(ROOT).parts) or page.name == "SOUL.md":
                continue
            for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                if re.match(r"[a-z]+:|#", link):
                    continue
                self.assertTrue((page.parent / unquote(link.split("#")[0])).exists(), f"{page.relative_to(ROOT)}: {link}")


if __name__ == "__main__":
    unittest.main()
