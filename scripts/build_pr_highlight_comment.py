#!/usr/bin/env python3
"""Build sticky PR comment body for highlight plot previews."""

import json
import sys
from pathlib import Path


def build_comment(
    diff_json_path: str,
    output_path: str,
    repo: str,
    pr_number: str,
    assets_sha: str,
    highlights_dir: str,
) -> None:
    with open(diff_json_path, encoding="utf-8") as handle:
        diff = json.load(handle)

    # Pinned to the gh-pages-assets commit, so the images survive the PR's
    # preview cleanup and are never served stale from the CDN cache.
    cdn_base = f"https://cdn.jsdelivr.net/gh/{repo}@{assets_sha}/previews/pr-{pr_number}"
    highlight_path = Path(highlights_dir)
    png_files = sorted(highlight_path.glob("*.png")) if highlight_path.exists() else []

    # Numbers and statuses come from scripts/diff_csv_rows.py.
    papers: dict[int, dict] = {}
    for csv_path, rows in diff.items():
        table = Path(csv_path).stem
        for row in rows:
            paper = papers.setdefault(row["Highlight #"], {"row": row, "tables": {}})
            if paper["tables"].get(table) != "new":
                paper["tables"][table] = row["Highlight Status"]

    # A lone paper is labelled by author instead (see highlight_runner.py).
    numbers_note = "Numbers on the plots match the list below. " if len(papers) > 1 else ""
    lines = [
        "## Highlight plots for this PR",
        "",
        f"{numbers_note}A filled red star is a new paper, "
        "a hollow one a paper already in the database whose rows changed.",
        "",
    ]

    if png_files:
        lines.append("### Plot images")
        lines.append("")
        for png in png_files:
            url = f"{cdn_base}/{png.name}"
            lines.append(f"- **{png.stem}**: [PNG]({url})")
            lines.append(f"  ![{png.stem}]({url})")
        lines.append("")

    lines.append("### Papers")
    lines.append("")
    for number, paper in sorted(papers.items()):
        row = paper["row"]
        where = ", ".join(f"{status} in {table}" for table, status in paper["tables"].items())
        lines.append(
            f"{number}. **{row.get('Article Title', 'Unknown')}** "
            f"({row.get('Year', '')}, {row.get('Platform', '')}): {where} - {row.get('Link', '')}"
        )

    Path(output_path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    if len(sys.argv) != 7:
        raise SystemExit(
            "Usage: build_pr_highlight_comment.py "
            "<diff.json> <output.md> <repo> <pr_number> <assets_sha> <highlights_dir>"
        )
    build_comment(
        diff_json_path=sys.argv[1],
        output_path=sys.argv[2],
        repo=sys.argv[3],
        pr_number=sys.argv[4],
        assets_sha=sys.argv[5],
        highlights_dir=sys.argv[6],
    )


if __name__ == "__main__":
    main()
