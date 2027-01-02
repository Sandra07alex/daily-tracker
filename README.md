# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 20

> ### The first principle is that you must not fool yourself, and you are the easiest person to fool.
>
> — **Richard Feynman**

<sub>Saturday, 02 January 2027</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **20** | **18 days** | **20** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 20 | 02 Jan 2027 | [The first principle is that you must not fool yourself, and you are t…](quotes/2027/2027-01-02.md) | Richard Feynman |
| 19 | 01 Jan 2027 | [If debugging is the process of removing software bugs, then programmi…](quotes/2027/2027-01-01.md) | Edsger W. Dijkstra |
| 18 | 31 Dec 2026 | [Code is like humor. When you have to explain it, it's bad.](quotes/2026/2026-12-31.md) | Cory House |
| 17 | 30 Dec 2026 | [Controlling complexity is the essence of computer programming.](quotes/2026/2026-12-30.md) | Brian Kernighan |
| 16 | 29 Dec 2026 | [Deleted code is debugged code.](quotes/2026/2026-12-29.md) | Jeff Sickel |
| 15 | 28 Dec 2026 | [There are only two hard things in Computer Science: cache invalidatio…](quotes/2026/2026-12-28.md) | Phil Karlton |
| 14 | 27 Dec 2026 | [Fix the cause, not the symptom.](quotes/2026/2026-12-27.md) | Steve Maguire |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries every hour, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
