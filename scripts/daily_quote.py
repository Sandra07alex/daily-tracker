"""Publish a random quote of the day and rebuild the README dashboard.

Run once a day (by GitHub Actions). It:
  1. picks a random quote from data/quotes.json that hasn't been used yet
     (once every quote has been used, a new round starts),
  2. saves it as quotes/<year>/<date>.md,
  3. regenerates README.md with today's quote, stats and recent quotes.

If today's quote already exists it does nothing, so re-running is safe.
Set TIP_DATE=YYYY-MM-DD to pretend it is another day (for testing).
"""

import datetime as dt
import json
import os
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUOTES_FILE = ROOT / "data" / "quotes.json"
QUOTES_DIR = ROOT / "quotes"
README = ROOT / "README.md"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
HEADING = re.compile(r"^# Day (\d+) · (.+)$")


def today() -> dt.date:
    override = os.environ.get("TIP_DATE")
    if override:
        return dt.date.fromisoformat(override)
    return dt.datetime.now(IST).date()


def quote_path(day: dt.date) -> Path:
    return QUOTES_DIR / str(day.year) / f"{day.isoformat()}.md"


def published() -> list[dict]:
    """All published quotes, oldest first."""
    entries = []
    for path in sorted(QUOTES_DIR.glob("*/*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        match = HEADING.match(lines[0]) if lines else None
        text = next((line[2:] for line in lines if line.startswith("> ")), None)
        if not match or text is None:
            continue
        entries.append({
            "day": int(match.group(1)),
            "author": match.group(2),
            "text": text,
            "date": dt.date.fromisoformat(path.stem),
            "path": path.relative_to(ROOT).as_posix(),
        })
    return entries


def pick_quote(quotes: list[dict], entries: list[dict], day: dt.date) -> dict:
    """Random quote not yet used in the current round."""
    round_start = len(entries) - len(entries) % len(quotes)
    used = {e["text"] for e in entries[round_start:]}
    remaining = [q for q in quotes if q["text"] not in used] or quotes
    return random.Random(day.isoformat()).choice(remaining)


def write_quote(day: dt.date, number: int, quote: dict) -> None:
    path = quote_path(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = (
        f"# Day {number} · {quote['author']}\n\n"
        f"*{day.strftime('%d %B %Y')}*\n\n"
        f"> {quote['text']}\n\n"
        f"— **{quote['author']}**\n"
    )
    path.write_text(text, encoding="utf-8", newline="\n")


def current_streak(dates: set, day: dt.date) -> int:
    streak = 0
    while day in dates:
        streak += 1
        day -= dt.timedelta(days=1)
    return streak


def shorten(text: str, limit: int = 70) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def build_readme(entries: list[dict], total_quotes: int, day: dt.date) -> str:
    latest = entries[-1]
    streak = current_streak({e["date"] for e in entries}, day)
    authors = len({e["author"] for e in entries})
    recent_rows = "\n".join(
        f"| {e['day']} | {e['date'].strftime('%d %b %Y')} | "
        f"[{shorten(e['text'])}]({e['path']}) | {e['author']} |"
        for e in reversed(entries[-7:])
    )

    return f"""# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day {latest['day']}

> ### {latest['text']}
>
> — **{latest['author']}**

<sub>{day.strftime('%A, %d %B %Y')}</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **{len(entries)}** | **{streak} day{'s' if streak != 1 else ''}** | **{authors}** | **{total_quotes}** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
{recent_rows}

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries 5 times a day, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
"""


def main() -> None:
    day = today()
    if quote_path(day).exists():
        print(f"Quote for {day} already published; nothing to do.")
        return

    quotes = json.loads(QUOTES_FILE.read_text(encoding="utf-8"))
    entries = published()
    number = len(entries) + 1
    quote = pick_quote(quotes, entries, day)

    write_quote(day, number, quote)
    entries = published()
    README.write_text(build_readme(entries, len(quotes), day), encoding="utf-8", newline="\n")

    message = f"docs: quote of the day #{number} · {quote['author']}"
    print(message)
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as fh:
            fh.write(f"message={message}\n")


if __name__ == "__main__":
    main()
