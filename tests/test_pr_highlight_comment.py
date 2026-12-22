"""Tests for the PR highlight comment body."""

import json

from scripts.build_pr_highlight_comment import build_comment


def test_comment_lists_each_paper_once_and_pins_images(tmp_path):
    diff = {
        "data/qec_exp.csv": [
            {"Article Title": "P1", "Year": "2025", "Platform": "Ion traps", "Link": "https://p1",
             "Highlight #": 1, "Highlight Status": "new"},
            {"Article Title": "P1", "Year": "2025", "Platform": "Ion traps", "Link": "https://p1",
             "Highlight #": 1, "Highlight Status": "new"},
            {"Article Title": "P2", "Year": "2020", "Platform": "NMR", "Link": "https://p2",
             "Highlight #": 2, "Highlight Status": "changed"},
        ],
        "data/entangled_state_error_exp.csv": [
            {"Article Title": "P1", "Year": "2025", "Platform": "Ion traps", "Link": "https://p1",
             "Highlight #": 1, "Highlight Status": "changed"},
        ],
    }
    diff_path = tmp_path / "diff.json"
    diff_path.write_text(json.dumps(diff))
    pngs = tmp_path / "pngs"
    pngs.mkdir()
    (pngs / "nkd_plot.png").write_bytes(b"png")
    out = tmp_path / "comment.md"

    build_comment(str(diff_path), str(out), "o/r", "7", "abc123", str(pngs))
    body = out.read_text()

    assert "https://cdn.jsdelivr.net/gh/o/r@abc123/previews/pr-7/nkd_plot.png)" in body
    assert "?v=" not in body and "tweet" not in body.lower()
    assert body.count("**P1**") == 1
    assert "1. **P1** (2025, Ion traps): new in qec_exp, changed in entangled_state_error_exp - https://p1" in body
    assert "2. **P2** (2020, NMR): changed in qec_exp - https://p2" in body
    assert "Numbers on the plots" in body


def test_comment_for_one_paper_does_not_mention_numbers(tmp_path):
    diff_path = tmp_path / "diff.json"
    diff_path.write_text(json.dumps({"data/qec_exp.csv": [
        {"Article Title": "P1", "Year": "2025", "Highlight #": 1, "Highlight Status": "new"},
    ]}))
    out = tmp_path / "comment.md"

    build_comment(str(diff_path), str(out), "o/r", "7", "abc123", str(tmp_path / "none"))
    body = out.read_text()

    assert "Numbers on the plots" not in body
    assert "**P1**" in body
