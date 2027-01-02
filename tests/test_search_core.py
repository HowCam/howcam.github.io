import base64
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))

import search_core  # noqa: E402


def decode_varints(value):
    raw = base64.b64decode(value)
    values = []
    current = 0
    shift = 0
    for byte in raw:
        current |= (byte & 0x7F) << shift
        if byte & 0x80:
            shift += 7
        else:
            values.append(current)
            current = 0
            shift = 0
    return values


def decode_postings(value):
    values = decode_varints(value)
    result = {}
    doc_id = 0
    for index in range(0, len(values), 2):
        doc_id += values[index]
        result[doc_id] = values[index + 1]
    return result


class ExtractionTests(unittest.TestCase):
    def test_extract_sections_cleans_html_and_math(self):
        html = (
            '<p>前言内容</p>'
            '<h2 id="sec-1">第一节 函数'
            '<a class="headerlink" href="#sec-1">¶</a></h2>'
            '<p>函数的单调性 <span class="arithmatex">\\(x^2\\)</span></p>'
            '<div data-search-exclude><p>不该出现</p></div>'
            '<h3 id="sec-2">第二节</h3>'
            '<ul><li>列表项</li></ul>'
        )
        sections = search_core.extract_sections(html)
        self.assertEqual(len(sections), 3)
        self.assertEqual(sections[0]["heading"], "")
        self.assertEqual(sections[0]["text"], "前言内容")
        self.assertEqual(sections[1]["id"], "sec-1")
        self.assertEqual(sections[1]["heading"], "第一节 函数")
        self.assertEqual(sections[1]["text"], "函数的单调性")
        self.assertEqual(sections[2]["heading"], "第二节")
        self.assertIn("列表项", sections[2]["text"])
        self.assertNotIn("不该出现", " ".join(s["text"] for s in sections))

    def test_extract_page_sections_respects_exclude_and_adds_parent(self):
        page = types.SimpleNamespace(
            url="math/test/",
            title="测试页面",
            meta={},
            content='<p>页面概述</p><h2 id="a">小节</h2><p>小节正文</p>',
        )
        records = search_core.extract_page_sections(page)
        self.assertEqual(records[0][0], "math/test/")
        self.assertEqual(records[0][1], "测试页面")
        self.assertEqual(records[0][3], "页面概述")
        self.assertTrue(any(record[0] == "math/test/#a" for record in records))
        self.assertTrue(all("#" not in record[0] for record in records[:1]))

        excluded = types.SimpleNamespace(
            url="math/excluded/",
            title="排除",
            meta={"search": {"exclude": True}},
            content="<p>内容</p>",
        )
        self.assertEqual(search_core.extract_page_sections(excluded), [])


class IndexBuilderTests(unittest.TestCase):
    def build_sample(self):
        records = [
            ["math/", "数学", "", "包含函数和导数的页面"],
            ["math/#hanshu", "数学", "函数", "函数的单调性与导数"],
            ["chem/", "化学", "", "钠的化学性质与氧化还原反应"],
        ]
        return search_core.build_search_index(records)

    def test_manifest_and_shards(self):
        index = self.build_sample()
        manifest = index["manifest"]
        self.assertEqual(manifest["version"], 1)
        custom = manifest["config"]["custom"]
        self.assertEqual(len(custom["shards"]), len(index["shards"]))
        self.assertEqual(custom["docCount"], 3)
        self.assertIn("separator", manifest["config"])
        self.assertTrue(any("函数" in line for shard in index["shards"] for line in shard[0][3:]))
        self.assertIn("hanshu", index["pinyin"]["terms"])
        self.assertEqual(index["pinyin"]["cmap"].get("函"), "han")
        self.assertIn("函数", index["vocab"]["c"])

    def test_pinyin_postings_roundtrip(self):
        index = self.build_sample()
        postings = decode_postings(index["pinyin"]["terms"]["hanshu"])
        self.assertIn(1, postings)
        self.assertEqual(postings[1] & 2, 2)  # heading
        self.assertEqual(postings[1] & 4, 4)  # body of the section heading
        postings2 = decode_postings(index["pinyin"]["terms"]["daoshu"])
        self.assertIn(1, postings2)

    def test_write_files(self):
        index = self.build_sample()
        with tempfile.TemporaryDirectory() as temp:
            search_dir = Path(temp) / "search"
            search_core.write_search_index(index, search_dir)
            manifest = json.loads((search_dir / "search_index.json").read_text())
            for shard in manifest["config"]["custom"]["shards"]:
                self.assertTrue((search_dir / shard).is_file())
            self.assertTrue((search_dir / "data" / "vocab.json").is_file())
            self.assertTrue((search_dir / "data" / "pinyin.json").is_file())
            first = json.loads((search_dir / manifest["config"]["custom"]["shards"][0]).read_text())
            self.assertEqual(len(first), 3)


class BuiltSiteTests(unittest.TestCase):
    @unittest.skipUnless(
        (ROOT / "site" / "search" / "search_index.json").is_file(),
        "site not built",
    )
    def test_built_search_index_is_clean_custom_index(self):
        search_dir = ROOT / "site" / "search"
        manifest = json.loads((search_dir / "search_index.json").read_text(encoding="utf-8"))
        custom = manifest["config"]["custom"]
        self.assertEqual(manifest["version"], 1)
        self.assertFalse(manifest.get("docs"))
        self.assertEqual(custom["docCount"] > 1000, True)

        docs = []
        for shard in custom["shards"]:
            docs.extend(json.loads((search_dir / shard).read_text(encoding="utf-8")))
        self.assertEqual(len(docs), custom["docCount"])
        self.assertFalse(any("<p>" in doc[3] or "<li>" in doc[3] for doc in docs))
        self.assertFalse(any("\\frac" in doc[3] or "\\begin" in doc[3] for doc in docs))
        self.assertTrue(all(not doc[0].startswith("http") for doc in docs))
        self.assertFalse(any("/demos/" in doc[0] for doc in docs))
        page_urls = {doc[0] for doc in docs if "#" not in doc[0]}
        self.assertGreater(len(page_urls), 200)
        self.assertTrue((search_dir / "data" / "vocab.json").is_file())
        self.assertTrue((search_dir / "data" / "pinyin.json").is_file())


if __name__ == "__main__":
    unittest.main()
