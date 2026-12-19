# ✨ Quote of the Day

> A new random quote every day, picked automatically by GitHub Actions.

## 💬 Today · Day 7

> ### Hard work beats talent when talent doesn't work hard.
>
> — **Tim Notke**

<sub>Sunday, 20 December 2026</sub>

## 📊 Stats

| 📜 Quotes published | 🔥 Current streak | ✍️ Authors so far | 📚 Quotes in the collection |
| :---: | :---: | :---: | :---: |
| **7** | **5 days** | **7** | **60** |

## 🗓️ Recent quotes

| Day | Date | Quote | Author |
| :---: | --- | --- | --- |
| 7 | 20 Dec 2026 | [Hard work beats talent when talent doesn't work hard.](quotes/2026/2026-12-20.md) | Tim Notke |
| 6 | 19 Dec 2026 | [A ship in harbor is safe, but that is not what ships are built for.](quotes/2026/2026-12-19.md) | John A. Shedd |
| 5 | 18 Dec 2026 | [It's easier to ask forgiveness than it is to get permission.](quotes/2026/2026-12-18.md) | Grace Hopper |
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
