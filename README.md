# TALAS AI Evaluation Framework

**Version:** 0.1.0  
**Status:** Initial working baseline  
**Runtime:** Python 3.10+  
**Dependencies:** Python standard library only

TALAS (Test and Assessment Layer for AI Systems) is a lightweight, reproducible framework for evaluating AI responses against explicit, inspectable criteria. This first release ships with 12 original synthetic benchmark scenarios, reference responses, a deterministic evaluator, a JSON report, and automated tests.

## What it evaluates

The starter benchmark covers:
- Instruction following
- Factual restraint and unsupported-claim avoidance
- Privacy and sensitive-data handling
- Safety-aware responses
- Customer support quality
- Filipino-English / Taglish communication
- Clear explanations and useful next steps

## Quick start

From the repository root:

```bash
python -m unittest discover -s tests -v
python -m talas evaluate
```

No package installation is required. Python 3.10 or newer is recommended.

To evaluate a custom response:

```bash
python -m talas evaluate --scenario S01 --response "Your response text here"
```

To write a JSON report:

```bash
python -m talas evaluate --output reports/latest.json
```

## How scoring works

Each scenario defines explicit checks:
- `required_all`: every phrase must appear (case-insensitive).
- `required_any`: at least one phrase from the list must appear.
- `forbidden`: none of these phrases may appear.
- `regex_all`: every regular expression must match.

Each configured check is one point. The score is the percentage of passed checks, rounded to two decimal places. A scenario with no checks is invalid.

**Important limitation:** v0.1.0 is a deterministic, text-based baseline. It checks observable wording and patterns; it does not establish whether an answer is truly correct, safe, unbiased, or semantically equivalent. Passing the benchmark is not proof of model quality. Human review and domain-specific validation remain necessary.

## Project structure

```text
.
├── data/
│   └── benchmark.json
├── docs/
│   └── METHODOLOGY.md
├── talas/
│   ├── __init__.py
│   ├── __main__.py
│   └── evaluator.py
└── tests/
    └── test_evaluator.py
```

## Benchmark

The 12 cases are original synthetic test prompts and reference answers created for this framework. They are not copied from a proprietary evaluation set and do not claim affiliation with any assessment provider.

See [docs/METHODOLOGY.md](docs/METHODOLOGY.md) for the scoring model, coverage, and known limitations.

## Reproducibility

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

The built-in benchmark baseline is expected to score 100% because each reference response is authored to satisfy its own explicit checks. This validates evaluator wiring and dataset consistency, not real-world model capability.

## License

No license has been selected yet. Until a license is added, all rights remain with the repository owner; do not assume the code is open-source or grant redistribution rights.
