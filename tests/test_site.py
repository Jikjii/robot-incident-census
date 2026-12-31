import csv

from census.site import build, counts, main, render, read_incidents
from census.validate import COLUMNS

ROW = {
    "id": "RIC-2026-001",
    "date": "2026-03-14",
    "robot_type": "warehouse",
    "company": "Example <Robotics>",
    "location": "Columbus, Ohio, US",
    "summary": 'A robot reportedly struck a worker & "stopped".',
    "harm": "injury",
    "evidence": "unknown",
    "source_tier": "A",
    "sources": "https://example.gov/report/123 https://news.example.com/story?a=1&b=2",
    "added": "2026-10-12",
}


def _write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def test_counts_include_zeros_in_order():
    rows = [ROW, {**ROW, "id": "RIC-2026-002", "robot_type": "robotaxi"}]
    pairs = dict(counts(rows, "robot_type", ["robotaxi", "warehouse", "humanoid"]))
    assert pairs == {"robotaxi": 1, "warehouse": 1, "humanoid": 0}


def test_every_source_is_linked_and_values_are_escaped():
    page = render([ROW])
    assert 'href="https://example.gov/report/123"' in page
    assert 'href="https://news.example.com/story?a=1&amp;b=2"' in page
    assert "Example &lt;Robotics&gt;" in page
    assert "<Robotics>" not in page
    assert "&amp; &quot;stopped&quot;" in page


def test_newest_incident_first():
    older = {**ROW, "id": "RIC-2025-001", "date": "2025-01-05"}
    newer = {**ROW, "id": "RIC-2026-009", "date": "2026-09"}
    page = render([older, ROW, newer])
    assert page.index("RIC-2026-009") < page.index("RIC-2026-001") < page.index("RIC-2025-001")


def test_build_writes_page_and_nojekyll(tmp_path):
    data = tmp_path / "incidents.csv"
    _write(data, [ROW])
    page = build(data, tmp_path / "docs")
    assert page.read_text(encoding="utf-8").startswith("<!doctype html>")
    assert (tmp_path / "docs" / ".nojekyll").exists()


def test_cli(tmp_path, capsys):
    data = tmp_path / "incidents.csv"
    _write(data, [ROW])
    assert main(["--data", str(data), "--out", str(tmp_path / "out")]) == 0
    assert "Wrote" in capsys.readouterr().out
    assert main(["--bogus"]) == 2


def test_shipped_site_matches_data():
    rows = read_incidents("data/incidents.csv")
    with open("docs/index.html", encoding="utf-8") as handle:
        assert handle.read() == render(rows), "docs/index.html is stale: run python -m census site"
