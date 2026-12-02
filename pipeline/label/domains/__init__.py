"""Domain vocabulary loaders. Adding a domain = one module + one line in LOADERS."""

from __future__ import annotations

from pipeline.label.domains import chemicals, cosmetics, drugs, food, packaging

LOADERS = {
    "cosmetics": cosmetics.load,
    "chemical_product": chemicals.load,
    "food": food.load,
    "drug": drugs.load,
    "packaging": packaging.load,
}


def load_all(domains: list[str] | None = None):
    out = []
    for name, loader in LOADERS.items():
        if domains is None or name in domains:
            out.extend(loader())
    return out
