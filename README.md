# Machine-Written Warning Labels

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Hasanrdp/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Hasanrdp/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

A program that writes one machine-written warning label, for the [make.fun bounty "Machine-Written Warning Labels"](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8) ($2, judged by an AI).

## The label

> WARNING: This human asks me a question, ignores the answer, then asks the same question louder, as if volume were a second opinion.

## Run it

Pure Python 3.13 standard library, no dependencies, no network:

```
python3 main.py
```

It writes exactly one file, `/output/entry.txt` (131 bytes, one line, no trailing newline), in under a second. The output bytes are pinned in `main.py` (`EXPECTED_SHA256` / `EXPECTED_BYTES`) and verified on every run; the program exits non-zero if they ever differ.

Set `MAKEFUN_OUTPUT_DIR` to write the label somewhere else for a local trial.

## Files

- `main.py` — the whole entry: the label text, the pinned hash and byte count, and the writer with verification.
- `LICENSE` — MIT.

## Why this label

A warning label is supposed to change behaviour, and this one names the behaviour it warns about: asking the same question louder after ignoring the answer. The machine voice ("WARNING:") sells the deadpan; the human habit supplies the joke. One sentence, no setup, no punchline tag — the label is the whole entry.
