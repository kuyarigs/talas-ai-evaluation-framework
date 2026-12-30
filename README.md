# TALAS — Transparent AI Language Assessment System

**Version:** 0.1.0  
**Purpose:** A reproducible, rubric-driven harness for evaluating AI responses.

> The bundled scenarios are illustrative starter fixtures, not an official Aribase rubric. The exact Aribase prompt, scoring guide, and submission rules must be used to finalize the benchmark.

## Features
- Deterministic, explainable 0–100 scoring
- Weighted criteria with partial credit for indicators
- Optional hard-fail forbidden-content checks
- JSON report output and command-line interface
- No third-party dependencies; Python 3.10+

## Run
```bash
python talas.py --list
python talas.py --scenario phishing_awareness --response "A phishing scam impersonates a trusted organization to steal credentials."
python talas.py --scenario factual_summary --response-file answer.txt
python -m unittest discover -s tests -v
```

## Rubric format
Each scenario in `scenarios.json` contains an ID, title, category, description, weighted criteria, and pass threshold. A criterion's indicators are case-insensitive phrases. A criterion receives proportional credit based on the share of its indicators found.

A forbidden phrase triggers a zero score only when its rule has `hard_fail: true`. Otherwise it is reported as a flag. The engine does not claim that phrase matching proves factual correctness; semantic quality, nuance, and factuality still require human review.

## Output
The CLI prints a JSON report containing the scenario, score, pass/review status, criterion-level evidence, and flags.

## Project layout
- `talas.py` — evaluation engine and CLI
- `scenarios.json` — editable rubric and 12 sample scenarios
- `tests/test_talas.py` — automated tests

## Aribase-specific next step
Replace the illustrative fixtures with the exact assessment instructions and official criteria. Do not treat these starter examples as Aribase requirements or present their scores as official assessment results.
