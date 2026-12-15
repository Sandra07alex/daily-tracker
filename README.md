# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 2

> ### The best error message is the one that never shows up.
>
> — **Thomas Fuchs**

<sub>Monday, 14 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **2** | **1 day** | **2** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 2 | 14 Dec 2026 | [The best error message is the one that never shows up.](quotes/2026/2026-12-14.md) | Thomas Fuchs |
| 1 | 12 Dec 2026 | [Clean code always looks like it was written by someone who cares.](quotes/2026/2026-12-12.md) | Michael Feathers |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day (it tries 5 times a day, in case GitHub skips a run), [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
