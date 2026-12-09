"""Year is the year of the paper's first arXiv version (docs/DOCUMENTATION.md)."""

import csv
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
EXPERIMENTS = ["qec_exp", "msd_exp", "entangled_state_error_exp", "physical_qubits", "qubit_count"]
ARXIV = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arXiv\.)(?:(\d{2})\d{2}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/(\d{2})\d{5})", re.I)


def arxiv_year(link):
    m = ARXIV.search(link)
    if not m:
        return None
    yy = int(m.group(1) or m.group(2))
    return (1900 if yy > 90 else 2000) + yy


def test_arxiv_year():
    assert arxiv_year("https://arxiv.org/abs/2102.06132") == 2021
    assert arxiv_year("https://doi.org/10.48550/arXiv.2509.25326") == 2025
    assert arxiv_year("https://arxiv.org/abs/quant-ph/9802018") == 1998
    assert arxiv_year("https://arxiv.org/abs/cond-mat/9904003v1") == 1999
    assert arxiv_year("https://www.nature.com/articles/nature13017") is None


def test_years_match_arxiv_links():
    wrong = []
    for name in EXPERIMENTS:
        with open(DATA / f"{name}.csv", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                y = arxiv_year(r["Link"])
                if y is not None and int(r["Year"]) != y:
                    wrong.append(f"{name}: {r['First Author']} {r['Year']} (arXiv {y})")
    assert wrong == []
