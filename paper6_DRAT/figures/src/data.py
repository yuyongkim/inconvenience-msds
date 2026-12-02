"""Read the results file named in paper6_DRAT/version.json, the single source of every plotted number."""

from __future__ import annotations

import json
from functools import lru_cache

from style import PILOT


@lru_cache(maxsize=1)
def pilot() -> dict:
    return json.loads(PILOT.read_text(encoding="utf-8"))


def vocab_rows(order_domains: list[str], order_langs: list[str]) -> list[tuple[str, str, dict]]:
    """(domain, lang, summary) for every measured pair, in display order."""
    vocab = pilot()["vocabulary"]
    return [(d, l, vocab[d][l]) for d in order_domains if d in vocab
            for l in order_langs if l in vocab[d]]


def failures(summary: dict) -> int:
    return sum(summary["failure_buckets"].values())
