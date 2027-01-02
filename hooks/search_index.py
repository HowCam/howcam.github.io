"""MkDocs hook that builds the custom search index.

The custom index conflicts with Material's built-in search index, so this
hook intentionally runs last (priority -100) and replaces
``<site>/search/search_index.json`` plus the generated ``search/data`` files.
"""

from __future__ import annotations

from pathlib import Path
import sys
from typing import Any

from mkdocs.plugins import event_priority

# The hooks directory is not on sys.path when MkDocs imports this file.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import search_core  # noqa: E402

_pages: dict[str, list[list[str]]] = {}


def on_config(config: Any, **kwargs: Any) -> Any:
    _pages.clear()
    return config


def on_page_context(context: Any, *, page: Any, config: Any, nav: Any) -> Any:
    _pages[str(page.url)] = search_core.extract_page_sections(page)
    return context


@event_priority(-100)
def on_post_build(config: Any, **kwargs: Any) -> None:
    records: list[list[str]] = []
    for url in sorted(_pages):
        records.extend(_pages[url])

    index = search_core.build_search_index(records)
    site_dir = Path(config.site_dir)
    search_dir = site_dir / "search"
    search_dir.mkdir(parents=True, exist_ok=True)
    search_core.write_search_index(index, search_dir)
