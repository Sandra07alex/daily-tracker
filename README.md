# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 15

> ### There are only two hard things in Computer Science: cache invalidation and naming things.
>
> — **Phil Karlton**

<sub>Monday, 28 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **15** | **13 days** | **15** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 15 | 28 Dec 2026 | [There are only two hard things in Computer Science: cache invalidatio…](quotes/2026/2026-12-28.md) | Phil Karlton |
| 14 | 27 Dec 2026 | [Fix the cause, not the symptom.](quotes/2026/2026-12-27.md) | Steve Maguire |
| 13 | 26 Dec 2026 | [You miss 100% of the shots you don't take.](quotes/2026/2026-12-26.md) | Wayne Gretzky |
| 12 | 25 Dec 2026 | [Most good programmers do programming not because they expect to get p…](quotes/2026/2026-12-25.md) | Linus Torvalds |
| 11 | 24 Dec 2026 | [Perseverance is not a long race; it is many short races one after the…](quotes/2026/2026-12-24.md) | Walter Elliot |
| 10 | 23 Dec 2026 | [Knowledge is power.](quotes/2026/2026-12-23.md) | Francis Bacon |
| 9 | 22 Dec 2026 | [The only way to do great work is to love what you do.](quotes/2026/2026-12-22.md) | Steve Jobs |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries every hour, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
