# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 18

> ### Code is like humor. When you have to explain it, it's bad.
>
> — **Cory House**

<sub>Thursday, 31 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **18** | **16 days** | **18** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 18 | 31 Dec 2026 | [Code is like humor. When you have to explain it, it's bad.](quotes/2026/2026-12-31.md) | Cory House |
| 17 | 30 Dec 2026 | [Controlling complexity is the essence of computer programming.](quotes/2026/2026-12-30.md) | Brian Kernighan |
| 16 | 29 Dec 2026 | [Deleted code is debugged code.](quotes/2026/2026-12-29.md) | Jeff Sickel |
| 15 | 28 Dec 2026 | [There are only two hard things in Computer Science: cache invalidatio…](quotes/2026/2026-12-28.md) | Phil Karlton |
| 14 | 27 Dec 2026 | [Fix the cause, not the symptom.](quotes/2026/2026-12-27.md) | Steve Maguire |
| 13 | 26 Dec 2026 | [You miss 100% of the shots you don't take.](quotes/2026/2026-12-26.md) | Wayne Gretzky |
| 12 | 25 Dec 2026 | [Most good programmers do programming not because they expect to get p…](quotes/2026/2026-12-25.md) | Linus Torvalds |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries every hour, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
