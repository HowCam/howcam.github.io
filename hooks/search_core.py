"""Search index builder for the Starship site.

This module is intentionally independent of MkDocs so it can be unit-tested
directly.  The MkDocs hook in ``search_index.py`` feeds it page sections and
writes the resulting files into ``<site_dir>/search``.
"""

from __future__ import annotations

import base64
import json
import math
import re
import unicodedata
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

import jieba
from pypinyin import lazy_pinyin

# ---------------------------------------------------------------------------
# Text extraction
# ---------------------------------------------------------------------------

HAN = r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
HAN_RE = re.compile(f"[{HAN}]")
HAN_RUN_RE = re.compile(f"[{HAN}]+")
CJK_WORD_RE = re.compile(f"[{HAN}]+")
ASCII_WORD_RE = re.compile(r"[a-z0-9]+")
WHITESPACE_RE = re.compile(r"\s+")
ZERO_WIDTH_RE = re.compile(r"[\u200b-\u200f\ufeff\u2060]")
RAW_MATH_RE = re.compile(
    r"\$\$.*?\$\$|\$[^$\n]{1,500}\$|\\\[.*?\\\]|\\\(.*?\\\)",
    re.DOTALL,
)
TEX_COMMAND_RE = re.compile(r"\\[A-Za-z]+")

SKIP_TAGS = {"script", "style", "svg", "noscript", "template", "canvas"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
BLOCK_TAGS = {
    "address", "article", "aside", "blockquote", "br", "dd", "div", "dl",
    "dt", "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4",
    "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre",
    "section", "table", "tbody", "td", "tfoot", "th", "thead", "tr", "ul",
}


def clean_text(value: str) -> str:
    value = ZERO_WIDTH_RE.sub("", value)
    # Drop raw TeX/math delimiters that were not wrapped by arithmatex and
    # strip command names so formulas don't pollute search results.
    value = RAW_MATH_RE.sub(" ", value)
    value = value.replace("$", " ")
    value = TEX_COMMAND_RE.sub(" ", value)
    value = WHITESPACE_RE.sub(" ", value)
    return value.strip()


class _SectionParser(HTMLParser):
    """Extract heading-delimited sections from rendered page HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.sections: list[dict] = []
        self._current = self._new_section()
        self._ignored: list[str] = []
        self._heading: list[str] | None = None
        self._heading_tag: str | None = None
        self._heading_id: str | None = None

    @staticmethod
    def _new_section() -> dict:
        return {
            "id": None,
            "level": 0,
            "heading": [],
            "text": [],
        }

    def _should_skip(self, tag: str, attrs: dict[str, str]) -> bool:
        if tag in SKIP_TAGS:
            return True
        if "data-search-exclude" in attrs:
            return True
        classes = (attrs.get("class") or "").split()
        # MathJax/KaTeX source and Markdown heading permalink anchors.
        if "arithmatex" in classes or "headerlink" in classes:
            return True
        if "md-content__button" in classes:
            return True
        if tag == "span" and any(c.startswith("katex") for c in classes):
            return True
        return False

    def handle_starttag(self, tag: str, attrs) -> None:
        attrs = {key: value or "" for key, value in attrs}

        if self._ignored:
            if tag not in VOID_TAGS:
                self._ignored.append(tag)
            return

        if self._should_skip(tag, attrs):
            if tag not in VOID_TAGS:
                self._ignored.append(tag)
            return

        if re.fullmatch(r"h[1-6]", tag):
            self._finish_section()
            self._heading = []
            self._heading_tag = tag
            self._heading_id = attrs.get("id") or None
            self._current["level"] = int(tag[1])
            self._current["id"] = self._heading_id
            if tag in BLOCK_TAGS:
                self._current["text"].append(" ")
            return

        if tag in BLOCK_TAGS:
            if self._heading is not None:
                self._heading.append(" ")
            else:
                self._current["text"].append(" ")

    def handle_startendtag(self, tag: str, attrs) -> None:
        if self._ignored:
            return
        attrs = {key: value or "" for key, value in attrs}
        if self._should_skip(tag, attrs):
            return
        if tag in BLOCK_TAGS:
            if self._heading is not None:
                self._heading.append(" ")
            else:
                self._current["text"].append(" ")

    def handle_endtag(self, tag: str) -> None:
        if self._ignored:
            if tag == self._ignored[-1]:
                self._ignored.pop()
            elif tag in self._ignored:
                # Tolerate malformed / auto-closed markup.
                while self._ignored and self._ignored[-1] != tag:
                    self._ignored.pop()
                if self._ignored:
                    self._ignored.pop()
            return

        if self._heading is not None and tag == self._heading_tag:
            self._current["heading"] = "".join(self._heading)
            self._heading = None
            self._heading_tag = None
            self._heading_id = None
            return

        if tag in BLOCK_TAGS:
            if self._heading is not None:
                self._heading.append(" ")
            else:
                self._current["text"].append(" ")

    def handle_data(self, data: str) -> None:
        if self._ignored:
            return
        if self._heading is not None:
            self._heading.append(data)
        else:
            self._current["text"].append(data)

    def _finish_section(self) -> None:
        section = self._current
        heading = clean_text("".join(section["heading"]))
        text = clean_text("".join(section["text"]))
        if heading or text:
            section["heading"] = heading
            section["text"] = text
            self.sections.append(section)
        self._current = self._new_section()

    def close(self) -> None:
        super().close()
        self._finish_section()


def extract_sections(html: str) -> list[dict]:
    parser = _SectionParser()
    parser.feed(html or "")
    parser.close()
    return parser.sections


def extract_page_sections(page) -> list[list[str]]:
    """Return search records ``[url, page_title, heading, text]`` for a page."""
    meta = getattr(page, "meta", None) or {}
    search_meta = meta.get("search") or {}
    if search_meta.get("exclude"):
        return []

    page_url = str(page.url or "")
    page_title = str(meta.get("title") or getattr(page, "title", "") or page_url).strip()
    sections = extract_sections(getattr(page, "content", "") or "")

    records: list[list[str]] = []
    preface_text = ""

    # Always add a page-level document so Material's grouped result UI can
    # always find a parent article for every page, even when only a section
    # matches.
    for index, section in enumerate(sections):
        if index == 0 and not section["heading"]:
            preface_text = section["text"]
            break
        break

    records.append([page_url, page_title, "", preface_text])

    for section in sections:
        heading = section["heading"]
        text = section["text"]
        if not heading and not text:
            continue
        # The preface is already represented by the page-level document.
        if not heading and text == preface_text:
            continue
        anchor = section.get("id")
        location = f"{page_url}#{anchor}" if anchor else page_url
        records.append([location, page_title, heading, text])

    return records


# ---------------------------------------------------------------------------
# Tokenisation / index construction
# ---------------------------------------------------------------------------

MAX_BODY_CHARS = 2600  # Guard against pathological pages; normal text is far shorter.

# jieba writes a noisy log line on first use; keep builds/tests quiet.
jieba.setLogLevel(60)


def _normalise_for_index(text: str) -> str:
    text = unicodedata.normalize("NFKC", text or "").lower()
    return ZERO_WIDTH_RE.sub("", text)


def _han_tokens(text: str) -> list[str]:
    if not HAN_RE.search(text):
        return []
    tokens: list[str] = []
    for token in jieba.cut(text, cut_all=False):
        token = token.strip()
        if token and HAN_RE.search(token):
            tokens.append(token)
    return tokens


_FULL_CHAR_PINYIN: dict[str, str] | None = None


def _full_char_pinyin() -> dict[str, str]:
    """Default pinyin for every CJK unified ideograph (for typo fallback)."""
    global _FULL_CHAR_PINYIN
    if _FULL_CHAR_PINYIN is not None:
        return _FULL_CHAR_PINYIN
    mapping: dict[str, str] = {}
    for codepoint in range(0x4E00, 0x9FA6):
        char = chr(codepoint)
        py = lazy_pinyin(char)
        if not py:
            continue
        value = "".join(ch for ch in py[0].lower() if "a" <= ch <= "z")
        if value:
            mapping[char] = value
    _FULL_CHAR_PINYIN = mapping
    return mapping


def _pinyin_forms(word: str) -> list[str]:
    if not HAN_RE.search(word):
        return []
    syllables = [s.lower() for s in lazy_pinyin(word) if s]
    syllables = ["".join(ch for ch in s if "a" <= ch <= "z") for s in syllables]
    syllables = [s for s in syllables if s]
    if not syllables:
        return []
    forms = ["".join(syllables)]
    if len(syllables) > 1:
        forms.append("".join(s[0] for s in syllables))
    return list(dict.fromkeys(forms))


def _encode_varints(values: Iterable[int]) -> str:
    buf = bytearray()
    for value in values:
        value = int(value)
        while value >= 0x80:
            buf.append((value & 0x7F) | 0x80)
            value >>= 7
        buf.append(value)
    return base64.b64encode(bytes(buf)).decode("ascii")


def _pinyin_postings(term_map: dict[int, int]) -> str:
    """Encode ``doc_id -> field flag bitmask`` postings."""
    values: list[int] = []
    previous = 0
    first = True
    for doc_id in sorted(term_map):
        flags = term_map[doc_id]
        delta = doc_id if first else doc_id - previous
        first = False
        previous = doc_id
        values.extend((delta, flags))
    return _encode_varints(values)


def build_search_index(records: list[list[str]]) -> dict:
    """Build all search index files in memory.

    Returns a dict with ``manifest``, ``vocab``, ``pinyin`` and ``shards``.
    """
    docs: list[list[str]] = []
    for url, page_title, heading, text in records:
        text = clean_text(text)
        if len(text) > MAX_BODY_CHARS:
            text = text[:MAX_BODY_CHARS].rstrip() + "…"
        heading = clean_text(heading)
        page_title = clean_text(page_title) or url
        docs.append([str(url), page_title, heading, text])

    cjk_vocab: set[str] = set()
    cjk_token_df: dict[str, int] = defaultdict(int)
    ascii_vocab: set[str] = set()
    char_pinyin: dict[str, str] = dict(_full_char_pinyin())
    # term -> doc_id -> flags (bit 1 title, bit 2 heading, bit 4 body)
    pinyin_terms: dict[str, dict[int, int]] = defaultdict(dict)

    for doc_id, (url, page_title, heading, text) in enumerate(docs):
        is_page = "#" not in url

        title_field = page_title if is_page else ""
        heading_field = "" if is_page else heading
        body_field = text

        # --- CJK vocabulary / pinyin terms -------------------------------
        for field_name, field_text, flag in (
            ("title", title_field, 1),
            ("heading", heading_field, 2),
            ("body", body_field, 4),
        ):
            if not field_text:
                continue

            # Phrase-level pinyin for titles and headings (supports
            # continuous pinyin queries for whole headings).
            if field_name in ("title", "heading"):
                han_runs = HAN_RUN_RE.findall(field_text)
                if han_runs:
                    phrase = "".join(han_runs)
                    for form in _pinyin_forms(phrase):
                        # Very long headings produce noise; keep reasonably
                        # sized full/initial forms only.
                        if 2 <= len(form) <= 64:
                            pinyin_terms[form].setdefault(doc_id, 0)
                            pinyin_terms[form][doc_id] |= flag

            tokens = _han_tokens(field_text)
            for token in tokens:
                if len(token) >= 2:
                    cjk_vocab.add(token)
                    cjk_token_df[token] += 1
                # Single-character words create huge, noisy pinyin postings
                # (de/shi/yu/...) and add little search value.
                if len(token) < 2:
                    continue
                forms = _pinyin_forms(token)
                # Initials are useful for titles/headings, but in body text
                # they collide massively (sj/sy/...) and bloat the index.
                if field_name == "body":
                    forms = forms[:1]
                for form in forms:
                    if 2 <= len(form) <= 64:
                        pinyin_terms[form].setdefault(doc_id, 0)
                        pinyin_terms[form][doc_id] |= flag

        # --- ASCII vocabulary (for typo correction / segmentation) -------
        for field_text in (title_field, heading_field, body_field):
            if not field_text:
                continue
            lowered = _normalise_for_index(field_text)
            for token in ASCII_WORD_RE.findall(lowered):
                if len(token) >= 2 and len(token) <= 48:
                    ascii_vocab.add(token)

    pinyin_json_terms: dict[str, str] = {}
    for term in sorted(pinyin_terms):
        postings = pinyin_terms[term]
        # Drop body-only, single-document pinyin terms: they barely help
        # pinyin search but take a disproportionate amount of index space.
        if len(postings) == 1 and next(iter(postings.values())) == 4:
            continue
        pinyin_json_terms[term] = _pinyin_postings(postings)

    # Split documents into shards; doc IDs remain the concatenation order.
    shard_count = 4 if len(docs) >= 4 else 1
    shard_size = max(1, math.ceil(len(docs) / shard_count))
    shards: list[list[list[str]]] = []
    for start in range(0, len(docs), shard_size):
        shards.append(docs[start:start + shard_size])

    separator = (
        "[\\s\\u200b\\u3000\\-、。，．？！；：,./!?;:()（）\\[\\]【】《》"
        "<>\"'“”‘’]+"
    )
    manifest = {
        "version": 1,
        "config": {
            "lang": ["zh"],
            "separator": separator,
            "pipeline": [],
            "fields": {"title": {"boost": 500}, "text": {"boost": 1}},
            "custom": {
                "version": 1,
                "vocab": "data/vocab.json",
                "pinyin": "data/pinyin.json",
                "shards": [
                    f"data/docs-{index}.json" for index in range(len(shards))
                ],
                "docCount": len(docs),
            },
        },
        "docs": [],
    }

    # Tokens that only occur once add little segmentation value (the raw
    # substring scan still finds them) while inflating the vocabulary file.
    cjk_vocab = {token for token in cjk_vocab if cjk_token_df[token] >= 2}
    vocab = {
        "c": sorted(cjk_vocab),
        "a": sorted(ascii_vocab),
    }
    pinyin = {
        "terms": pinyin_json_terms,
        "cmap": char_pinyin,
    }

    return {
        "manifest": manifest,
        "vocab": vocab,
        "pinyin": pinyin,
        "shards": shards,
    }


def write_search_index(index: dict, search_dir: Path) -> None:
    search_dir = Path(search_dir)
    data_dir = search_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Remove stale shards from previous builds.
    for old in data_dir.glob("docs-*.json"):
        old.unlink()

    dump = lambda obj: json.dumps(
        obj, ensure_ascii=False, separators=(",", ":"), default=str
    )
    for i, shard in enumerate(index["shards"]):
        (data_dir / f"docs-{i}.json").write_text(dump(shard), encoding="utf-8")
    (data_dir / "vocab.json").write_text(dump(index["vocab"]), encoding="utf-8")
    (data_dir / "pinyin.json").write_text(dump(index["pinyin"]), encoding="utf-8")
    (search_dir / "search_index.json").write_text(
        dump(index["manifest"]), encoding="utf-8"
    )
