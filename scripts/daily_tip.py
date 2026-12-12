"""Publish today's developer tip and rebuild the README dashboard.

Run once a day (by GitHub Actions). It:
  1. picks the next tip from data/tips.json,
  2. saves it as tips/<year>/<date>.md,
  3. regenerates README.md with today's tip, stats and recent tips.

If today's tip already exists it does nothing, so re-running is safe.
Set TIP_DATE=YYYY-MM-DD to pretend it is another day (for testing).
"""

import datetime as dt
import json
import os
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIPS_FILE = ROOT / "data" / "tips.json"
TIPS_DIR = ROOT / "tips"
README = ROOT / "README.md"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
HEADING = re.compile(r"^# Day (\d+) · (.+?): (.+)$")

EMOJI = {
    "Git": "🌿",
    "Linux": "🐧",
    "Python": "🐍",
    "JavaScript": "⚡",
    "CSS": "🎨",
    "Tools": "🧰",
}


def today() -> dt.date:
    override = os.environ.get("TIP_DATE")
    if override:
        return dt.date.fromisoformat(override)
    return dt.datetime.now(IST).date()


def tip_path(day: dt.date) -> Path:
    return TIPS_DIR / str(day.year) / f"{day.isoformat()}.md"


def published() -> list[dict]:
    """All published tips, oldest first."""
    entries = []
    for path in sorted(TIPS_DIR.glob("*/*.md")):
        first_line = path.read_text(encoding="utf-8").splitlines()[0]
        match = HEADING.match(first_line)
        if not match:
            continue
        entries.append({
            "day": int(match.group(1)),
            "category": match.group(2),
            "title": match.group(3),
            "date": dt.date.fromisoformat(path.stem),
            "path": path.relative_to(ROOT).as_posix(),
        })
    return entries


def render_body(tip: dict) -> str:
    parts = [tip["body"]]
    if tip.get("code"):
        parts.append(f"```{tip.get('lang', '')}\n{tip['code']}\n```")
    return "\n\n".join(parts)


def write_tip(day: dt.date, number: int, tip: dict) -> Path:
    path = tip_path(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = (
        f"# Day {number} · {tip['category']}: {tip['title']}\n\n"
        f"*{day.strftime('%d %B %Y')}*\n\n"
        f"{render_body(tip)}\n"
    )
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def current_streak(dates: set, day: dt.date) -> int:
    streak = 0
    while day in dates:
        streak += 1
        day -= dt.timedelta(days=1)
    return streak


def build_readme(entries: list[dict], tip: dict, day: dt.date) -> str:
    latest = entries[-1]
    streak = current_streak({e["date"] for e in entries}, day)
    counts = Counter(e["category"] for e in entries)
    emoji = EMOJI.get(tip["category"], "💡")

    breakdown = " · ".join(
        f"{EMOJI.get(cat, '💡')} {cat} **{n}**" for cat, n in counts.most_common()
    )
    recent_rows = "\n".join(
        f"| {e['day']} | {e['date'].strftime('%d %b %Y')} | "
        f"{EMOJI.get(e['category'], '💡')} {e['category']} | "
        f"[{e['title']}]({e['path']}) |"
        for e in reversed(entries[-7:])
    )

    return f"""# 💡 Daily Dev Tips

> One small, practical developer tip every day, published automatically by GitHub Actions.

## {emoji} Today's tip · Day {latest['day']}

### {tip['title']}

`{tip['category']}` · {day.strftime('%d %B %Y')}

{render_body(tip)}

## 📊 Stats

| 📚 Tips published | 🔥 Current streak | 🗂️ Topics |
| :---: | :---: | :---: |
| **{len(entries)}** | **{streak} day{'s' if streak != 1 else ''}** | **{len(counts)}** |

{breakdown}

## 🗓️ Recent tips

| Day | Date | Topic | Tip |
| :---: | --- | --- | --- |
{recent_rows}

Browse every tip in the [`tips/`](tips) folder.

## ⚙️ How it works

Every day at 17:47 IST, [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_tip.py`](scripts/daily_tip.py). It picks the next tip from
[`data/tips.json`](data/tips.json), saves it under `tips/`, rebuilds this README and commits.

Want more tips? Add them to `data/tips.json`. When the list runs out it starts again from the top.
"""


def main() -> None:
    day = today()
    if tip_path(day).exists():
        print(f"Tip for {day} already published; nothing to do.")
        return

    tips = json.loads(TIPS_FILE.read_text(encoding="utf-8"))
    entries = published()
    number = len(entries) + 1
    tip = tips[(number - 1) % len(tips)]

    write_tip(day, number, tip)
    entries = published()
    README.write_text(build_readme(entries, tip, day), encoding="utf-8", newline="\n")

    message = f"docs: day {number} tip · {tip['title']}"
    print(message)
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as fh:
            fh.write(f"message={message}\n")


if __name__ == "__main__":
    main()
