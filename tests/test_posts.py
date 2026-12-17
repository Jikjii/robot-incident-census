import csv
from datetime import date

from census.posts import LIMIT, added_between, incident_posts, main, pack, thread
from census.validate import COLUMNS

ROW = {
    "id": "RIC-2026-001",
    "date": "2026-03-14",
    "robot_type": "warehouse",
    "company": "Example Robotics",
    "location": "Columbus, Ohio, US",
    "summary": "A robot reportedly struck a worker. The company said it stopped the line.",
    "harm": "injury",
    "evidence": "unknown",
    "source_tier": "A",
    "sources": "https://example.gov/report/123 https://news.example.com/story",
    "added": "2026-11-30",
}


def _write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def test_pack_breaks_between_sentences_and_keeps_all_text():
    text = "One two. Three four five six. Seven."
    chunks = pack(text, 16)
    assert chunks == ["One two.", "Three four five", "six. Seven."]
    assert " ".join(chunks) == text


def test_pack_splits_long_sentence_between_words():
    chunks = pack("alpha beta gamma delta epsilon", 11)
    assert chunks == ["alpha beta", "gamma delta", "epsilon"]
    assert all(len(chunk) <= 11 for chunk in chunks)


def test_incident_post_has_primary_link_and_plain_labels():
    posts = incident_posts(ROW)
    assert len(posts) == 1
    post = posts[0]
    assert "https://example.gov/report/123" in post
    assert "news.example.com" not in post
    assert "Harm: injury." in post
    assert "Robot's own record: not stated in sources." in post
    assert "reportedly" in post
    assert len(post) < LIMIT


def test_long_incident_continues_without_losing_text():
    summary = "First sentence is here. " + " ".join(f"word{n}" for n in range(60)) + ". Last one."
    long_row = {**ROW, "location": "Somewhere, " * 4 + "US", "summary": summary,
                "sources": "https://example.gov/" + "x" * 90}
    posts = incident_posts(long_row)
    assert len(posts) > 1
    assert all(len(post) < LIMIT for post in posts)
    assert posts[0].startswith("2026-03-14 · Example Robotics")
    assert posts[-1].endswith("x" * 90)
    joined = " ".join(posts)
    for n in range(60):
        assert f"word{n}" in joined
    assert "Last one." in joined and "…" not in joined


def test_added_between_is_inclusive_and_skips_bad_dates():
    rows = [ROW, {**ROW, "id": "RIC-2026-002", "added": "2026-11-23"},
            {**ROW, "id": "RIC-2026-003", "added": "not a date"}]
    picked = added_between(rows, date(2026, 11, 24), date(2026, 11, 30))
    assert [row["id"] for row in picked] == ["RIC-2026-001"]


def test_thread_without_new_incidents_still_reports_total():
    posts = thread([], 34, date(2026, 12, 2), 7)
    assert len(posts) == 2
    assert "no new incidents" in posts[0] and "34 in all" in posts[0]
    assert all(len(post) < LIMIT for post in posts)


def test_cli_writes_dated_file(tmp_path):
    data = tmp_path / "incidents.csv"
    _write(data, [ROW, {**ROW, "id": "RIC-2026-002", "added": "2026-10-01"}])
    assert main(["--data", str(data), "--date", "2026-12-02", "--out-dir", str(tmp_path / "posts")]) == 0
    text = (tmp_path / "posts" / "2026-12-02.md").read_text(encoding="utf-8")
    assert "## 1/3" in text and "## 3/3" in text
    assert "1 new incident added" in text and "2 in all" in text
    assert "https://example.gov/report/123" in text


def test_cli_rejects_bad_arguments(tmp_path):
    assert main(["--days", "0"]) == 2
    assert main(["--bogus", "x"]) == 2
