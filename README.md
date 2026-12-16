# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 4

> ### Excellence is a continuous process and not an accident.
>
> — **A. P. J. Abdul Kalam**

<sub>Thursday, 17 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **4** | **2 days** | **4** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 4 | 17 Dec 2026 | [Excellence is a continuous process and not an accident.](quotes/2026/2026-12-17.md) | A. P. J. Abdul Kalam |
| 3 | 16 Dec 2026 | [The best way to predict the future is to invent it.](quotes/2026/2026-12-16.md) | Alan Kay |
| 2 | 14 Dec 2026 | [The best error message is the one that never shows up.](quotes/2026/2026-12-14.md) | Thomas Fuchs |
| 1 | 12 Dec 2026 | [Clean code always looks like it was written by someone who cares.](quotes/2026/2026-12-12.md) | Michael Feathers |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries every hour, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
