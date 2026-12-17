"""Build the GitHub Pages site in docs/ from data/incidents.csv.

    python -m census site [--data data/incidents.csv] [--out docs]

Writes docs/index.html (one self-contained page: counts by robot type, harm and evidence status, and every
incident with links to all its sources) and docs/.nojekyll. The page is generated from the CSV only, so it
always matches the data; rebuild it after changing the data. Every value is HTML-escaped.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import urlparse

from census.validate import EVIDENCE, HARM, ROBOT_TYPES

USAGE = "usage: python -m census site [--data PATH] [--out DIR]"

ROBOT_ORDER = ["robotaxi", "surgical", "delivery", "warehouse", "industrial", "cobot", "humanoid", "service", "other"]
HARM_ORDER = ["fatality", "injury", "property", "near_miss", "none", "unknown"]
EVIDENCE_ORDER = ["logs_public", "logs_cited", "logs_disputed", "logs_unavailable", "under_investigation", "unknown"]
assert set(ROBOT_ORDER) == ROBOT_TYPES and set(HARM_ORDER) == HARM and set(EVIDENCE_ORDER) == EVIDENCE

TIER_LABEL = {"A": "A · official record", "B": "B · company", "C": "C · news"}

STYLE = """
:root{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5f5d57;--line:#dedbd2;--bar:#2f5d8a;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--fg:#ecebe6;--muted:#a8a69f;--line:#34332f;--bar:#7aa7d6;--card:#1e1e1c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:1.8rem;margin:0 0 4px}h2{font-size:1.2rem;margin:32px 0 12px}
p.lede{color:var(--muted);margin:0 0 16px;max-width:70ch}
a{color:var(--bar)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px}
.card h3{margin:0 0 8px;font-size:1rem}
.row{display:grid;grid-template-columns:9.5em 1fr 2.5em;gap:8px;align-items:center;font-size:.9rem;margin:4px 0}
.track{background:var(--line);border-radius:3px;height:10px}.fill{background:var(--bar);height:10px;border-radius:3px}
.n{text-align:right;font-variant-numeric:tabular-nums}
.tablewrap{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:.88rem}
th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
th{position:sticky;top:0;background:var(--card)}
td.id{white-space:nowrap;font-family:ui-monospace,monospace}
td.src a{display:block;white-space:nowrap}
td.sum{min-width:30ch}
footer{color:var(--muted);font-size:.85rem;margin-top:32px}
"""


def read_incidents(path: str | Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def counts(rows: list[dict[str, str]], column: str, order: list[str]) -> list[tuple[str, int]]:
    """Counts for every allowed value in a fixed order, zeros included."""
    tally = Counter(row[column] for row in rows)
    return [(value, tally.get(value, 0)) for value in order]


def _bars(title: str, pairs: list[tuple[str, int]]) -> str:
    top = max((n for _, n in pairs), default=0) or 1
    lines = [f'<div class="card"><h3>{escape(title)}</h3>']
    for value, n in pairs:
        width = round(100 * n / top)
        lines.append(
            f'<div class="row"><span>{escape(value)}</span>'
            f'<span class="track"><span class="fill" style="display:block;width:{width}%"></span></span>'
            f'<span class="n">{n}</span></div>'
        )
    lines.append("</div>")
    return "\n".join(lines)


def _source_links(sources: str) -> str:
    links = []
    for url in sources.split():
        host = urlparse(url).netloc or url
        links.append(f'<a href="{escape(url, quote=True)}" rel="noopener">{escape(host)}</a>')
    return "".join(links)


def sort_key(row: dict[str, str]) -> tuple[str, str]:
    return (row["date"], row["id"])


def render(rows: list[dict[str, str]]) -> str:
    ordered = sorted(rows, key=sort_key, reverse=True)
    latest = max((row["added"] for row in rows), default="")
    body_rows = []
    for row in ordered:
        body_rows.append(
            "<tr>"
            f'<td class="id">{escape(row["id"])}</td>'
            f'<td>{escape(row["date"])}</td>'
            f'<td>{escape(row["robot_type"])}</td>'
            f'<td>{escape(row["company"])}</td>'
            f'<td>{escape(row["location"])}</td>'
            f'<td class="sum">{escape(row["summary"])}</td>'
            f'<td>{escape(row["harm"])}</td>'
            f'<td>{escape(row["evidence"])}</td>'
            f'<td>{escape(TIER_LABEL.get(row["source_tier"], row["source_tier"]))}</td>'
            f'<td class="src">{_source_links(row["sources"])}</td>'
            "</tr>"
        )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Robot Incident Census</title>
<meta name="description" content="A public, sourced registry of robot incidents and whether anyone could prove what the robot did.">
<style>{STYLE}</style>
</head>
<body>
<main>
<h1>Robot Incident Census</h1>
<p class="lede">{len(rows)} incidents since January 2025, each with sources anyone can open. The census is a floor,
not a complete count, and not a finding of fault: every row reports what its sources say.
The evidence column records what the sources say about the robot's own data, logs or video.</p>
<div class="grid">
{_bars("By robot type", counts(rows, "robot_type", ROBOT_ORDER))}
{_bars("By harm", counts(rows, "harm", HARM_ORDER))}
{_bars("By evidence status", counts(rows, "evidence", EVIDENCE_ORDER))}
</div>
<h2>Every incident</h2>
<div class="tablewrap">
<table>
<thead><tr><th>ID</th><th>Date</th><th>Robot</th><th>Company</th><th>Location</th><th>Summary</th><th>Harm</th><th>Evidence</th><th>Best source</th><th>Sources</th></tr></thead>
<tbody>
{chr(10).join(body_rows)}
</tbody>
</table>
</div>
<footer>Generated from <a href="https://github.com/Jikjii/robot-incident-census/blob/main/data/incidents.csv">data/incidents.csv</a>.
Last row added {escape(latest)}. Rules: <a href="https://github.com/Jikjii/robot-incident-census/blob/main/METHODOLOGY.md">methodology</a>.
Corrections: open an issue with a source.</footer>
</main>
</body>
</html>
"""


def build(data: str | Path, out: str | Path) -> Path:
    rows = read_incidents(data)
    out_dir = Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    page = out_dir / "index.html"
    page.write_text(render(rows), encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    return page


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    data, out = "data/incidents.csv", "docs"
    while args:
        flag = args.pop(0)
        if flag in ("--data", "--out") and args:
            value = args.pop(0)
            if flag == "--data":
                data = value
            else:
                out = value
        else:
            print(USAGE, file=sys.stderr)
            return 2
    page = build(data, out)
    print(f"Wrote {page}")
    return 0
