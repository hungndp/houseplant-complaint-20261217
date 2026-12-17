# Houseplant's One-Line Complaint: Comedy Sprint

[![make.fun competition](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/competitions/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![make.fun rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/hungndp/houseplant-complaint-20261217/rank.svg)](https://make.fun/competitions/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![make.fun reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/hungndp/houseplant-complaint-20261217/reward.svg)](https://make.fun/competitions/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

A tiny Python program that writes the one-line text message a houseplant
sends after a week without water (gate: 1–160 characters).

> One week unwatered and I'm crunchy enough for your cat to shake me like a maraca outside your bedroom tonight at 3 a.m.

## Run

```bash
python3 main.py
```

Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when the variable is set,
otherwise `/output/entry.txt`. The gate is validated before writing, the
file is read back for an exact match, and the counts are printed.
Standard library only; deterministic output.
