"""Every data row has one value per column, and the QEC device columns follow the docs."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def test_rows_match_header():
    for path in DATA.glob("*.csv"):
        rows = list(csv.reader(path.open(encoding="utf-8-sig", newline="")))
        bad = [i + 1 for i, r in enumerate(rows) if len(r) != len(rows[0])]
        assert bad == [], f"{path.name}: lines {bad} don't have {len(rows[0])} fields"


def test_qec_device_columns():
    rows = list(csv.DictReader((DATA / "qec_exp.csv").open(encoding="utf-8-sig")))
    for r in rows:
        assert "?" not in r["Device"] + r["Physical system"], r["Link"]
        if "not reported: device name" in r["Notes"]:
            assert not r["Device"], r["Link"]
