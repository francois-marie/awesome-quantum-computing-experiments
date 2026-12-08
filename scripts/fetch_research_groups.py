#!/usr/bin/env python3
"""Resolve every paper in ``data/*.csv`` to a research group via OpenAlex.

Writes ``data/research_groups.csv`` with one row per unique paper link:

    Link, Research Group, Institutions, Org Type, Country, Source

* ``Research Group``: first-author institution (short name), or the manual
  value from the ``Research Group`` column of ``qec_exp.csv`` when present.
* ``Institutions``: all distinct author institutions, ``; `` separated.
* ``Org Type``: ``industry`` when the first author is at a company,
  ``academic`` when no company appears, ``mixed`` otherwise.
* ``Source``: ``manual``, ``openalex``, ``openalex-noaff`` (the work exists
  but carries no author affiliations) or ``unresolved`` (no matching work).

The script is idempotent: existing rows whose ``Source`` is ``manual`` are
kept verbatim, and resolved rows are only refetched with ``--refresh``.
OpenAlex needs no API key; a contact e-mail is passed for the polite pool.

Usage:
    python scripts/fetch_research_groups.py [--refresh] [--limit N]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

import yaml

OUT = Path("data/research_groups.csv")
FIELDS = ["Link", "Research Group", "Institutions", "Org Type", "Country", "Source"]
MAILTO = "fm.le.regent@gmail.com"
API = "https://api.openalex.org"
RATE_STATE: dict[str, bool] = {}

COMPANY_HINTS = re.compile(
    r"\b(google|ibm|microsoft|amazon|aws|quantinuum|honeywell|ionq|quera|atom computing|pasqal|rigetti|"
    r"alice\s*&\s*bob|psiquantum|xanadu|intel|nvidia|iqm|oxford ionics|infleqtion|coldquanta|"
    r"planqc|alpine quantum|aqt|q-ctrl|quantware|nord quantique|photonic inc|diraq|silicon quantum computing)\b",
    re.I,
)

# One short name per organisation, used for both Research Group and Institutions:
# name variants and sub-units map to it; separate institutions (CNRS, Perimeter...) don't.
ALIASES = {
    "Google Quantum AI": ["Google (United States)", "Google (United Kingdom)", "Google Research"],
    "Google DeepMind": ["Google DeepMind (United Kingdom)"],
    "IBM Research": ["IBM (United States)", "IBM (Denmark)", "IBM (Germany)", "IBM Denmark", "IBM Quantum",
                     "IBM T.J. Watson Research Center", "IBM Research - Thomas J. Watson Research Center",
                     "IBM Research - Almaden", "IBM Research - Zurich", "IBM Research - Cambridge (United States)"],
    "Microsoft": ["Microsoft (United States)", "Microsoft Quantum", "Microsoft Azure Quantum"],
    "Amazon (AWS)": ["Amazon (AWS)", "Amazon (United States)", "AWS Center for Quantum Computing"],
    "QuEra": ["QuEra Computing", "QuEra Computing (United States)"],
    "Infleqtion": ["ColdQuanta, Inc., DBA Infleqtion (United States)"],
    "Rigetti": ["Rigetti Computing", "Rigetti Computing (United States)"],
    "Alice & Bob": ["Alice & Bob (France)"],
    "Raytheon BBN": ["RTX (United States)"],
    "Boeing": ["The Boeing Company"],
    "NTT": ["NTT Basic Research Laboratories"],
    "Harvard": ["Harvard University", "Harvard-Smithsonian Center for Astrophysics", "Center for Astrophysics Harvard & Smithsonian"],
    "MIT": ["Massachusetts Institute of Technology", "MIT Lincoln Laboratory", "Harvard–MIT Division of Health Sciences and Technology"],
    "Caltech": ["California Institute of Technology"],
    "Delft": ["Delft University of Technology", "QuTech"],
    "Innsbruck": ["Universität Innsbruck", "University of Innsbruck", "Institute for Quantum Optics and Quantum Information Innsbruck"],
    "Maryland": ["University of Maryland", "University of Maryland, College Park", "Joint Quantum Institute",
                 "Joint Center for Quantum Information and Computer Science"],
    "Waterloo": ["University of Waterloo", "Institute for Quantum Computing"],
    "Perimeter Institute": ["Perimeter Institute for Theoretical Physics"],
    "Sherbrooke": ["Université de Sherbrooke", "Institut quantique"],
    "UCSB": ["University of California, Santa Barbara"],
    "UC Berkeley": ["University of California, Berkeley"],
    "UC Davis": ["University of California, Davis"],
    "UC Riverside": ["University of California, Riverside"],
    "USTC": ["University of Science and Technology of China", "Hefei National Center for Physical Sciences at Nanoscale"],
    "Yale": ["Yale University"],
    "NIST": ["National Institute of Standards and Technology", "Information Technology Laboratory"],
    "Stanford": ["Stanford University"],
    "UChicago": ["University of Chicago"],
    "UMass Amherst": ["University of Massachusetts Amherst"],
    "UConn": ["University of Connecticut"],
    "Michigan": ["University of Michigan"],
    "Duke": ["Duke University"],
    "Princeton": ["Princeton University"],
    "Columbia": ["Columbia University"],
    "Georgia Tech": ["Georgia Institute of Technology"],
    "Auburn": ["Auburn University"],
    "Jülich": ["Forschungszentrum Jülich", "Ernst Ruska Centre"],
    "RWTH Aachen": ["RWTH Aachen University"],
    "Oxford": ["University of Oxford"],
    "Copenhagen": ["University of Copenhagen"],
    "Wisconsin": ["University of Wisconsin–Madison"],
    "Tsinghua": ["Tsinghua University"],
    "Zhejiang": ["Zhejiang University"],
    "Aalto": ["Aalto University"],
    "Bristol": ["University of Bristol"],
    "Southampton": ["University of Southampton"],
    "Durham": ["Durham University"],
    "Basel": ["University of Basel"],
    "Stuttgart": ["University of Stuttgart"],
    "Dortmund": ["TU Dortmund University"],
    "Sydney": ["The University of Sydney"],
    "Melbourne": ["The University of Melbourne"],
    "UNSW": ["UNSW Sydney"],
    "USC": ["University of Southern California"],
    "Leiden": ["Leiden University"],
    "TU Darmstadt": ["Technische Universität Darmstadt"],
    "EPFL": ["École Polytechnique Fédérale de Lausanne"],
    "CNRS": ["Centre National de la Recherche Scientifique"],
    "CEA": ["Commissariat à l'Énergie Atomique et aux Énergies Alternatives", "Service de Physique de l'État Condensé"],
    "Institut d'Optique": ["Institut d'Optique Graduate School", "Laboratoire Charles Fabry"],
    "ENS Paris": ["Laboratoire de Physique de l'Ecole Normale Supérieure", "École Normale Supérieure - PSL"],
    "ENS Lyon": ["École Normale Supérieure de Lyon"],
    "PSL University": ["Université Paris Sciences et Lettres"],
    "Université Paris Cité": ["Sorbonne Paris Cité"],
    "Paris-Saclay": ["Université Paris-Saclay"],
    "Mines Paris": ["École Nationale Supérieure des Mines de Paris", "Centre Automatique et Systèmes"],
    "Inria": ["INRIA", "Institut national de recherche en sciences et technologies du numérique", "QUANTIC: QUANTum Information Circuits"],
    "TNO": ["Netherlands Organisation for Applied Scientific Research"],
    "RIKEN": ["RIKEN Center for Interdisciplinary Theoretical and Mathematical Sciences"],
    "NASA Ames": ["NASA Ames Research Center", "Ames Research Center"],
    "LBNL": ["Lawrence Berkeley National Laboratory"],
    "Los Alamos": ["Los Alamos National Laboratory"],
    "PNNL": ["Pacific Northwest National Laboratory"],
    "Sandia": ["Sandia National Laboratories"],
    "CSIRO": ["Commonwealth Scientific and Industrial Research Organisation", "CSIRO Data61", "CSIRO Manufacturing", "Data61"],
    "NUS": ["National University of Singapore"],
    "VTT": ["VTT Technical Research Centre of Finland"],
    "IIT Kharagpur": ["Indian Institute of Technology Kharagpur"],
    "QSC Shenzhen": ["Quantum Science Center of Guangdong-Hong Kong-Macao Greater Bay Area"],
    "CQC2T": ["Centre for Quantum Computation and Communication Technology"],
}
SHORT_NAMES = {alias: name for name, aliases in ALIASES.items() for alias in aliases}


def short_name(name: str) -> str:
    """Short name of an institution; OpenAlex suffixes companies with a country, e.g. "NEC (Japan)"."""
    return SHORT_NAMES.get(name, re.sub(r" \([^()]*\)$", "", name))


ACADEMIC_HINTS = re.compile(
    r"\b(universit|institute|institut|college|school|eth|cnrs|cea|nist|jila|mit|caltech|ucsb|usTC|qutech|delft|harvard|yale|"
    r"innsbruck|maryland|waterloo|iqc|southampton|bristol|durham|sheffield|los alamos|academy|laborator|max planck|riken|nrc)\b",
    re.I,
)


def infer_org_type(group: str, institutions: str) -> str:
    """Fallback classification from names when OpenAlex has no affiliations."""
    text = f"{group} {institutions}"
    company = bool(COMPANY_HINTS.search(text))
    academic = bool(ACADEMIC_HINTS.search(text))
    if company and academic:
        return "mixed"
    if company:
        return "industry"
    if academic:
        return "academic"
    return ""


def load_yaml(path: str) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def paper_links(config: dict) -> tuple[list[str], dict[str, str]]:
    """Unique links across all CSVs plus manual group names from qec_exp.csv."""
    links: list[str] = []
    manual: dict[str, str] = {}
    for key, path in config["paths"]["data"].items():
        if key == "research_groups":
            continue
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                link = (row.get("Link") or "").strip()
                if not link:
                    continue
                if link not in links:
                    links.append(link)
                group = (row.get("Research Group") or "").strip()
                if group and group.lower() not in {"unknown", "research group"}:
                    manual.setdefault(link, group)
    return links, manual


def doi_from_link(link: str) -> str | None:
    m = re.search(r"doi\.org/(10\.\S+)", link)
    if m:
        return m.group(1).rstrip("/")
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([\w.\-]+?)(?:v\d+)?(?:\.pdf)?$", link)
    if m:
        return f"10.48550/arXiv.{m.group(1)}"
    m = re.search(r"nature\.com/articles/([\w\-]+)", link)
    if m:
        return f"10.1038/{m.group(1)}"
    m = re.search(r"science\.org/doi/(10\.\S+)", link)
    if m:
        return m.group(1)
    m = re.search(r"journals\.aps\.org/\w+/abstract/(10\.\S+)", link)
    if m:
        return m.group(1)
    return None


def get(url: str) -> dict | None:
    sep = "&" if "?" in url else "?"
    req = urllib.request.Request(f"{url}{sep}mailto={MAILTO}", headers={"User-Agent": f"aqce/1.0 ({MAILTO})"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:  # type: ignore[attr-defined]
            if e.code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(2)
    # Three 429s or errors in a row: treat as rate limited and stop querying.
    RATE_STATE["rate limited"] = True
    return None


def has_institutions(work: dict | None) -> bool:
    return bool(work) and any(a.get("institutions") for a in work.get("authorships") or [])


def find_work(link: str, title: str | None) -> dict | None:
    """Resolve by DOI first; if that version carries no affiliations (typical
    for arXiv-only records) look for another version of the same title."""
    doi = doi_from_link(link)
    work = None
    if doi:
        work = get(f"{API}/works/https://doi.org/{urllib.parse.quote(doi, safe='')}?select=id,title,authorships,publication_year")
        if has_institutions(work):
            return work
    if title:
        query = re.sub(r"[^\w\s-]", " ", title)[:200]
        res = get(f"{API}/works?search={urllib.parse.quote(query)}&per-page=5&select=id,title,authorships,publication_year")
        norm = lambda s: re.sub(r"\W+", " ", (s or "").lower()).strip()
        b = norm(title)
        for cand in (res or {}).get("results", []):
            a = norm(cand.get("title"))
            if a and (a == b or a in b or b in a) and has_institutions(cand):
                return cand
    return work


def summarise(work: dict) -> dict[str, str]:
    authorships = work.get("authorships") or []
    institutions: list[tuple[str, str, str]] = []  # (name, type, country)
    for a in authorships:
        for inst in a.get("institutions") or []:
            institutions.append((inst.get("display_name") or "", inst.get("type") or "", inst.get("country_code") or ""))
    first = [i for i in (authorships[0].get("institutions") if authorships else []) or []]
    first_names = [i.get("display_name") or "" for i in first]
    first_types = [i.get("type") or "" for i in first]

    def is_company(name: str, typ: str) -> bool:
        return typ == "company" or bool(COMPANY_HINTS.search(name))

    any_company = any(is_company(n, t) for n, t, _ in institutions)
    first_company = any(is_company(n, t) for n, t in zip(first_names, first_types))
    if not institutions:
        org_type = ""
    elif first_company and all(is_company(n, t) for n, t, _ in institutions):
        org_type = "industry"
    elif first_company:
        org_type = "industry"
    elif any_company:
        org_type = "mixed"
    else:
        org_type = "academic"

    counts = Counter(n for n, _, _ in institutions if n)
    group = first_names[0] if first_names else (counts.most_common(1)[0][0] if counts else "")
    country = Counter(c for _, _, c in institutions if c).most_common(1)
    return {
        "Research Group": short_name(group),
        "Institutions": "; ".join(dict.fromkeys(short_name(n) for n, _, _ in institutions if n)),
        "Org Type": org_type,
        "Country": country[0][0] if country else "",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refresh", action="store_true", help="re-query OpenAlex for already resolved rows")
    ap.add_argument("--limit", type=int, default=0, help="stop after N lookups (for testing)")
    ap.add_argument("--offline", action="store_true", help="no network: rewrite the CSV, filling Org Type from names")
    args = ap.parse_args()

    config = load_yaml("config.yaml")
    links, manual = paper_links(config)
    titles: dict[str, str] = {}
    for key, path in config["paths"]["data"].items():
        if key == "research_groups":
            continue
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                if row.get("Link"):
                    titles.setdefault(row["Link"].strip(), row.get("Article Title", ""))

    existing: dict[str, dict[str, str]] = {}
    if OUT.exists():
        with open(OUT, newline="") as f:
            existing = {r["Link"]: r for r in csv.DictReader(f)}

    rows: list[dict[str, str]] = []
    lookups = 0
    unresolved = 0
    for link in links:
        prev = existing.get(link)
        if prev and prev.get("Source") == "manual":
            rows.append(prev)
            continue
        if prev and prev.get("Source") == "openalex-noaff" and not args.refresh:
            rows.append(prev)
            continue
        if prev and prev.get("Source") == "openalex" and prev.get("Institutions") and not args.refresh:
            rows.append(prev)
            continue
        if args.offline or RATE_STATE.get("rate limited") or (args.limit and lookups >= args.limit):
            rows.append(prev or {"Link": link, "Research Group": manual.get(link, ""), "Institutions": "", "Org Type": "", "Country": "", "Source": "unresolved"})
            continue
        lookups += 1
        work = find_work(link, titles.get(link))
        time.sleep(0.15)
        if work:
            info = summarise(work)
            if manual.get(link):
                info["Research Group"] = manual[link]
            source = "openalex" if info["Institutions"] else "openalex-noaff"
            rows.append({"Link": link, **info, "Source": source})
            tag = "ok" if source == "openalex" else "noaff"
            print(f"{tag:6}{info['Research Group'] or '?':30.30} {info['Org Type']:8} {link}")
        else:
            unresolved += 1
            rows.append({"Link": link, "Research Group": manual.get(link, ""), "Institutions": "", "Org Type": "", "Country": "", "Source": "unresolved"})
            print(f"MISS {link}", file=sys.stderr)

    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in rows:
            if not r.get("Org Type"):
                r["Org Type"] = infer_org_type(r.get("Research Group", ""), r.get("Institutions", ""))
            w.writerow({k: r.get(k, "") for k in FIELDS})
    tally = Counter(r.get("Source", "") for r in rows)
    pending = sum(
        1
        for r in rows
        if r.get("Source") == "unresolved"
        or (r.get("Source") == "openalex" and not r.get("Institutions"))
    )
    print(f"\n{len(rows)} papers, {lookups} lookups this run -> {OUT}")
    for key in ("manual", "openalex", "openalex-noaff", "unresolved"):
        if tally.get(key):
            print(f"  {key:15} {tally[key]}")
    if RATE_STATE.get("rate limited"):
        print("OpenAlex rate limit hit (HTTP 429): remaining papers left untouched, rerun later.", file=sys.stderr)
    elif pending:
        print(f"{pending} paper(s) still to query: rerun `make groups`.")
    else:
        print("Nothing left to query: every paper is resolved or a known dead end.")
        print("Use --refresh to re-query everything, and fill dead ends by hand in the CSV.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
