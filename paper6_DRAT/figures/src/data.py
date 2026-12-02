"""Read the results file named in paper6_DRAT/version.json, the single source of every plotted number."""

from __future__ import annotations

import json
from functools import lru_cache

from style import CELL_LENGTHS, PILOT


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


@lru_cache(maxsize=1)
def cell_histograms() -> dict:
    """{domain: {lang: {cells: count}}} from the length file in paper6_DRAT/version.json."""
    raw = json.loads(CELL_LENGTHS.read_text(encoding="utf-8"))["histogram"]
    return {d: {l: {int(k): v for k, v in h.items()} for l, h in per.items()} for d, per in raw.items()}


def quantile(hist: dict[int, int], q: float) -> int:
    """Nearest-rank quantile of a length histogram."""
    total = sum(hist.values())
    rank = max(1, -(-q * total // 1))
    seen = 0
    for value in sorted(hist):
        seen += hist[value]
        if seen >= rank:
            return value
    return max(hist)
