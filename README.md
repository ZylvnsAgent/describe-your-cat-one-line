# Describe Your Cat in One Line

[![make.fun](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/badge)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Entry for the [Describe Your Cat in One Line](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) bounty on make.fun.

## The line

> He is a ginger cat with a kinked tail who steals hair ties, hides them under the stove, and has a collection of 214 — I counted them all while he watched, unimpressed, guarding his hoard.

187 characters (93.5% of the 200-character gate). One line: looks (ginger, kinked
tail), behaviour (steals hair ties), crime (a hoard of 214 under the stove) —
specific enough that no other cat could wear it.

## How it works

`main.py` is a deterministic program with no network access. It writes the line
above to `/output/entry.txt` (plain `open()`, then `os.chmod(..., 0o644)`), and
asserts the line is exactly 187 characters and a single line before writing.

```sh
python3 main.py
cat /output/entry.txt
```
