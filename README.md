# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 1

> ### Clean code always looks like it was written by someone who cares.
>
> — **Michael Feathers**

<sub>Saturday, 12 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **1** | **1 day** | **1** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 1 | 12 Dec 2026 | [Clean code always looks like it was written by someone who cares.](quotes/2026/2026-12-12.md) | Michael Feathers |

Browse every quote in the [`quotes/`](quotes) folder.

## ⚙️ How it works

Every day at 17:47 IST, [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_quote.py`](scripts/daily_quote.py). It picks a random quote from
[`data/quotes.json`](data/quotes.json) that hasn't appeared yet, saves it under `quotes/`,
rebuilds this README and commits.

Want more quotes? Add them to `data/quotes.json`.
