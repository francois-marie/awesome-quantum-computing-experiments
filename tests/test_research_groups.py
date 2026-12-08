"""Consistency checks between data/research_groups.csv and the experiment CSVs."""

import csv
import re
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "data"
EXPERIMENTS = ["qec_exp", "msd_exp", "entangled_state_error_exp", "physical_qubits", "qubit_count"]


def read(name):
    with open(DATA / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


GROUPS = read("research_groups")
BY_LINK = {r["Link"].strip(): r for r in GROUPS}
LINKS = {r["Link"].strip() for name in EXPERIMENTS for r in read(name)}
COMPANIES = set(yaml.safe_load((DATA.parent / "config.yaml").read_text())["companies"])


def institutions(row):
    return [i.strip() for i in row["Institutions"].split(";") if i.strip()]


def test_label_is_one_of_the_institutions():
    assert [r["Link"] for r in GROUPS if institutions(r) and r["Research Group"] not in institutions(r)] == []


def test_org_type_matches_companies():
    # academic exactly when no institution on the paper is a company
    wrong = [r["Link"] for r in GROUPS if institutions(r) and (r["Org Type"] == "academic") == bool(COMPANIES & set(institutions(r)))]
    assert wrong == []


def test_one_row_per_paper_link():
    assert len(BY_LINK) == len(GROUPS)


def test_no_orphan_rows():
    assert sorted(set(BY_LINK) - LINKS) == []


def test_each_arxiv_paper_has_one_link():
    ids = {}
    for link in LINKS:
        m = re.search(r"(?:arxiv\.org/abs/|arXiv\.)(\d{4}\.\d{4,5}|[a-z\-]+/\d{7})", link)
        if m:
            ids.setdefault(m.group(1), set()).add(link)
    assert {k: v for k, v in ids.items() if len(v) > 1} == {}


def test_resolved_rows_are_complete():
    for r in GROUPS:
        if r["Source"] in {"manual", "openalex"}:
            assert all(r[k].strip() for k in ["Research Group", "Institutions", "Country"]), r["Link"]
            assert r["Org Type"] in {"industry", "academic", "mixed"}, r["Link"]


def test_one_institution_per_label():
    # "Amazon (AWS)" is a name, not a PI or partner suffix
    labels = {r["Research Group"] for r in GROUPS} - {"Amazon (AWS)"}
    assert sorted(x for x in labels if " / " in x or x.endswith(")")) == []


def test_qec_labels_match_research_groups():
    for r in read("qec_exp"):
        row = BY_LINK.get(r["Link"].strip())
        if row:
            assert r["Research Group"] == row["Research Group"], r["Link"]
