"""Draft the weekly X thread from data/incidents.csv.

    python -m census posts [--data data/incidents.csv] [--date YYYY-MM-DD] [--days 7] [--out-dir posts]

Writes posts/YYYY-MM-DD.md: a numbered thread covering the incidents whose `added` date falls in the
`--days` days ending on `--date` (default: today). The thread opens with the week's count and the total,
gives one post per new incident (date, company, robot type, place, summary, harm, what the sources say
about the robot's own record, primary source link) and ends with where to find and correct the data.

Every post is kept under 280 characters, counting URLs at their full length (stricter than X, which
counts a link as 23). When an incident doesn't fit in one post, its summary continues in the next
post(s), split between sentences where possible, so no text is ever cut.
The file is a draft for a person to review and post; nothing here posts anything.
"""

from __future__ import annotations

import csv
import sys
from datetime import date, timedelta
from pathlib import Path

USAGE = "usage: python -m census posts [--data PATH] [--date YYYY-MM-DD] [--days N] [--out-dir DIR]"

LIMIT = 280  # every post must be strictly shorter than this
REPO_URL = "https://github.com/Jikjii/robot-incident-census"

HARM_TEXT = {
    "fatality": "a death",
    "injury": "injury",
    "property": "property damage",
    "near_miss": "a near miss",
    "none": "none reported",
    "unknown": "not stated",
}
EVIDENCE_TEXT = {
    "logs_public": "public",
    "logs_cited": "cited by an official source",
    "logs_disputed": "disputed",
    "logs_unavailable": "unavailable",
    "under_investigation": "under investigation",
    "unknown": "not stated in sources",
}


def read_incidents(path: str | Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def added_between(rows: list[dict[str, str]], start: date, end: date) -> list[dict[str, str]]:
    """Rows whose `added` date is in [start, end], oldest incident first."""
    picked = []
    for row in rows:
        try:
            added = date.fromisoformat(row.get("added", ""))
        except ValueError:
            continue
        if start <= added <= end:
            picked.append(row)
    return sorted(picked, key=lambda row: (row["date"], row["id"]))


def pack(text: str, room: int) -> list[str]:
    """Split text into chunks of at most `room` characters, breaking between sentences where possible,
    otherwise between words. No text is dropped."""
    words = " ".join(text.split()).split(" ")
    sentences: list[str] = []
    current: list[str] = []
    for word in words:
        current.append(word)
        if word.endswith((".", "?", "!")):
            sentences.append(" ".join(current))
            current = []
    if current:
        sentences.append(" ".join(current))
    pieces: list[str] = []
    for sentence in sentences:  # a sentence longer than the room is split between words
        if len(sentence) <= room:
            pieces.append(sentence)
            continue
        line = ""
        for word in sentence.split(" "):
            while len(word) > room:  # a single over-long token (rare): hard split
                if line:
                    pieces.append(line)
                    line = ""
                pieces.append(word[:room])
                word = word[room:]
            if line and len(line) + 1 + len(word) > room:
                pieces.append(line)
                line = word
            else:
                line = f"{line} {word}" if line else word
        if line:
            pieces.append(line)
    chunks: list[str] = []
    for piece in pieces:
        if chunks and len(chunks[-1]) + 1 + len(piece) <= room:
            chunks[-1] += " " + piece
        else:
            chunks.append(piece)
    return chunks


def incident_posts(row: dict[str, str]) -> list[str]:
    """One post per incident when it fits; otherwise the summary continues over the next posts."""
    sources = row.get("sources", "").split()
    head = f"{row['date']} · {row['company']} · {row['robot_type']}, {row['location']}"
    tail = (f"Harm: {HARM_TEXT.get(row['harm'], row['harm'])}. "
            f"Robot's own record: {EVIDENCE_TEXT.get(row['evidence'], row['evidence'])}.")
    if sources:
        tail += f"\n{sources[0]}"
    summary = " ".join(row["summary"].split())
    single = f"{head}\n{summary}\n{tail}"
    if len(single) < LIMIT:
        return [single]
    room = LIMIT - 1
    first_room = room - len(head) - 1
    if first_room < 40:  # an unusually long head gets a post of its own
        body = [head[:room], *pack(summary, room)]
    else:
        first = pack(summary, first_room)[0]
        rest = summary[len(first):].strip()
        body = [f"{head}\n{first}", *(pack(rest, room) if rest else [])]
    if len(body[-1]) + 1 + len(tail) < LIMIT:
        body[-1] = f"{body[-1]}\n{tail}"
    else:
        body.append(tail)
    return body


def thread(rows: list[dict[str, str]], total: int, end: date, days: int) -> list[str]:
    start = end - timedelta(days=days - 1)
    if rows:
        word = "incident" if len(rows) == 1 else "incidents"
        opener = (f"Robot Incident Census, week to {end.isoformat()}: {len(rows)} new {word} added "
                  f"({start.isoformat()} to {end.isoformat()}), {total} in all. "
                  "Each one sourced, with what the sources say about the robot's own record. 🧵")
    else:
        opener = (f"Robot Incident Census, week to {end.isoformat()}: no new incidents added "
                  f"({start.isoformat()} to {end.isoformat()}). {total} in all, each one sourced.")
    closer = ("The census is a floor, not a complete count, and not a finding of fault. "
              f"Every row links to its sources; corrections welcome with a source. {REPO_URL}")
    return [opener, *(post for row in rows for post in incident_posts(row)), closer]


def render(posts: list[str], end: date) -> str:
    lines = [f"# X thread draft, {end.isoformat()}", "",
             "Draft for review; nothing has been posted. Each post is under 280 characters.", ""]
    for number, post in enumerate(posts, start=1):
        lines += [f"## {number}/{len(posts)}", "", post, "", f"<!-- {len(post)} characters -->", ""]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    options = {"--data": "data/incidents.csv", "--date": "", "--days": "7", "--out-dir": "posts"}
    while args:
        arg = args.pop(0)
        if arg not in options or not args:
            print(USAGE, file=sys.stderr)
            return 2
        options[arg] = args.pop(0)
    try:
        end = date.fromisoformat(options["--date"]) if options["--date"] else date.today()
        days = int(options["--days"])
        if days < 1:
            raise ValueError
    except ValueError:
        print(USAGE, file=sys.stderr)
        return 2
    rows = read_incidents(options["--data"])
    new = added_between(rows, end - timedelta(days=days - 1), end)
    posts = thread(new, len(rows), end, days)
    too_long = [n for n, post in enumerate(posts, start=1) if len(post) >= LIMIT]
    if too_long:
        print(f"posts over the limit: {too_long}", file=sys.stderr)
        return 1
    out = Path(options["--out-dir"]) / f"{end.isoformat()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(posts, end), encoding="utf-8")
    print(f"wrote {out}: {len(posts)} posts, {len(new)} new incident(s)")
    return 0
