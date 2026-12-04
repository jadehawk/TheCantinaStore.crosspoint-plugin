import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import build_catalog as c
from build_extension_catalog import build as build_extensions

ROOT=Path(__file__).resolve().parents[1]
REPO="jadehawk/TheCantinaStore.crosspoint-plugin"
URL=f"https://raw.githubusercontent.com/{REPO}/main/reading-statistics-test-catalog.json"
NAME="Reading Statistics Test"


class CantinaFixtureTests(unittest.TestCase):
    def test_fixture_is_separate_and_preserved_by_refresh(self):
        fixture=json.loads((ROOT/"reading-statistics-test-catalog.json").read_text(encoding="utf-8"))
        p,=fixture["plugins"]
        self.assertEqual(p["name"],"reading-statistics")
        self.assertEqual(p["version"],"0.1.17")
        self.assertEqual(p["release"],"0.1.17")
        self.assertEqual(p["repository"],REPO)
        self.assertEqual(p["base"],f"https://raw.githubusercontent.com/{REPO}/0.1.17/reading-statistics.crosspoint-plugin/")
        v,=p["variants"]
        self.assertEqual(v["min_psram_mb"],2)
        self.assertEqual(v["files"],p["files"])
        self.assertEqual(v["base"],f"https://raw.githubusercontent.com/{REPO}/0.1.17/variants/full/reading-statistics.crosspoint-plugin/")
        for filename in ("catalog-lists.json","catalog-lists-capabilities.json"):
            lists=json.loads((ROOT/filename).read_text(encoding="utf-8"))["lists"]
            item,=[x for x in lists if x["title"]==NAME]
            self.assertEqual(item["url"],URL)
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/"reading-statistics-test-catalog.json").write_text(json.dumps(fixture))
            index=root/"catalog-lists.json"
            c.write_community_catalogs(root/"community-catalog.json",index,[],REPO,"main",c.COMMUNITY_CATALOG_MAX_BYTES)
            self.assertEqual(json.loads(index.read_text())["lists"][-1]["url"],URL)
            self.assertEqual(json.loads((root/"community-catalog.json").read_text())["plugins"],[])
            # A refresh with no extension candidates still carries the test list
            # into the capability-aware index.
            class EmptyClient:
                def search_repositories(self, query):
                    return []
            build_extensions(EmptyClient(),root,index,REPO,"main",seeds={})
            lists=json.loads((root/"catalog-lists-capabilities.json").read_text())["lists"]
            item,=[x for x in lists if x["title"]==NAME]
            self.assertEqual(item["kind"],"plugin")
            self.assertEqual(item["items"],"plugins")
            # The same opt-in fixture cannot be injected in the official index.
            c.write_community_catalogs(root/"community-catalog.json",index,[],"crosspoint-reader/crosspoint-plugin-hub","main",c.COMMUNITY_CATALOG_MAX_BYTES)
            self.assertFalse(any(x["title"]==NAME for x in json.loads(index.read_text())["lists"]))
