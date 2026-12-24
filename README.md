# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 12

> ### Most good programmers do programming not because they expect to get paid or get adulation by the public, but because it is fun to program.
>
> — **Linus Torvalds**

<sub>Friday, 25 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **12** | **10 days** | **12** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 12 | 25 Dec 2026 | [Most good programmers do programming not because they expect to get p…](quotes/2026/2026-12-25.md) | Linus Torvalds |
| 11 | 24 Dec 2026 | [Perseverance is not a long race; it is many short races one after the…](quotes/2026/2026-12-24.md) | Walter Elliot |
| 10 | 23 Dec 2026 | [Knowledge is power.](quotes/2026/2026-12-23.md) | Francis Bacon |
| 9 | 22 Dec 2026 | [The only way to do great work is to love what you do.](quotes/2026/2026-12-22.md) | Steve Jobs |
| 8 | 21 Dec 2026 | [Premature optimization is the root of all evil.](quotes/2026/2026-12-21.md) | Donald Knuth |
| 7 | 20 Dec 2026 | [Hard work beats talent when talent doesn't work hard.](quotes/2026/2026-12-20.md) | Tim Notke |
| 6 | 19 Dec 2026 | [A ship in harbor is safe, but that is not what ships are built for.](quotes/2026/2026-12-19.md) | John A. Shedd |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries every hour, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
