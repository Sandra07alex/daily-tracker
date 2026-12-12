# 💡 Daily Dev Tips

> One small, practical developer tip every day, published automatically by GitHub Actions.

## 🌿 Today's tip · Day 1

### Jump back to your previous branch

`Git` · 12 December 2026

Just like `cd -` in the shell, `git switch -` takes you back to the branch you were on before. Great for bouncing between a feature branch and `main`.

```bash
git switch -
```

## 📊 Stats

| 📚 Tips published | 🔥 Current streak | 🗂️ Topics |
| :---: | :---: | :---: |
| **1** | **1 day** | **1** |

🌿 Git **1**

## 🗓️ Recent tips

| Day | Date | Topic | Tip |
| :---: | --- | --- | --- |
| 1 | 12 Dec 2026 | 🌿 Git | [Jump back to your previous branch](tips/2026/2026-12-12.md) |

Browse every tip in the [`tips/`](tips) folder.

## ⚙️ How it works

Every day at 17:47 IST, [a GitHub Actions workflow](.github/workflows/daily-commit.yml)
runs [`scripts/daily_tip.py`](scripts/daily_tip.py). It picks the next tip from
[`data/tips.json`](data/tips.json), saves it under `tips/`, rebuilds this README and commits.

Want more tips? Add them to `data/tips.json`. When the list runs out it starts again from the top.
