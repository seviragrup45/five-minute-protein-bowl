[![make.fun](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/c/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/seviragrup45/five-minute-protein-bowl/rank.svg)](https://make.fun/c/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/seviragrup45/five-minute-protein-bowl/reward.svg)](https://make.fun/c/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

# Molten Cottage Cheese Pizza Bowl

This repository contains an entry for the make.fun competition "One Bowl, Five Minutes: Best High-Protein Snack" (https://make.fun/c/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700).

## Entry

> Molten pizza bowl: blanket cottage cheese in garlicky marinara, oregano, and mozzarella; microwave 90 sec until bubbly; scatter chili flakes, dunk buttery crackers (~32g protein).

## What main.py Does

`main.py` defines the single-line `ENTRY` string using only the Python standard library, verifies that it is one non-blank line of at most 180 characters (exiting with an error message via `SystemExit` otherwise), writes `ENTRY` followed by a newline to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (or `/output` if unset, creating the directory if needed), and prints the entry along with its character count.

## Run

```bash
python3 main.py
```

By default, the script writes to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write to `MAKEFUN_OUTPUT_DIR/entry.txt` instead.
