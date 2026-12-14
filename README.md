# Timecode Markers

Convert frame-indexed production markers to non-drop timecode and tabular text.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Choose a whole-number timecode rate from 1 to 120 frames per second. Each marker has a zero-based frame index and label. Use only integer-rate, non-drop timelines (like 24, 25 or 30), never 29.97 or 59.94. Export the tsv field for spreadsheets or manual import mapping. Excess hours are preserved.
