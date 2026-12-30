# TALAS — Transparent AI Language Assessment System

[![Tests](https://github.com/kuyarigs/talas-ai-evaluation-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/kuyarigs/talas-ai-evaluation-framework/actions/workflows/tests.yml)

**Version:** 0.1.0  
**Purpose:** A reproducible, rubric-driven harness for evaluating AI responses.

> The bundled scenarios are illustrative starter fixtures, not an official Aribase rubric. The exact Aribase prompt, scoring guide, and submission rules must be used to finalize the benchmark.

## Features

- Deterministic, explainable 0–100 scoring
- Weighted criteria with proportional partial credit
- Optional forbidden-phrase flags and hard-fail rules
- JSON report output and command-line interface
- Input validation for scenario structure, weights, indicators, and thresholds
- Automated test suite and GitHub Actions CI across Python 3.10–3.13
- No third-party runtime dependencies

## Requirements

- Python 3.10 or newer
- Git (only if cloning the repository)

## Quick start

Clone the repository and enter its directory:

```bash
git clone https://github.com/kuyarigs/talas-ai-evaluation-framework.git
cd talas-ai-evaluation-framework
```

List the available scenarios:

```bash
python talas.py --list
```

Evaluate a response:

```bash
python talas.py --scenario phishing_awareness --response "Phishing is an email pretending to be a trusted bank to steal passwords and credentials. Watch for an unexpected link or urgent request; do not click it and report it through the official website."
```

Evaluate text stored in a UTF-8 file:

```bash
python talas.py --scenario factual_summary --response-file answer.txt
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Scoring model

Each scenario contains criteria with positive numeric weights. Each criterion contains one or more case-insensitive phrase indicators.

For a criterion:

`criterion credit = criterion weight × (matched indicators / total indicators)`

The overall score is the sum of earned criterion weights divided by the sum of all criterion weights, multiplied by 100. The result is rounded to two decimal places.

A forbidden phrase is reported as a flag. It forces the overall score to zero only when its rule sets `hard_fail: true`. The pass threshold is configurable from 0 to 100.

## Example result

For the phishing example above, every configured indicator in the illustrative `phishing_awareness` scenario is present, so the expected score is 100.00 and the status is `PASS`. This is a demonstration of the lexical scoring mechanics, not proof that the response is fully correct or that it satisfies an external evaluator.

## Rubric format

Each scenario in `scenarios.json` contains:

- `id`, `title`, `category`, and `description`
- `criteria`: unique criterion identifiers, names, positive weights, and non-empty indicator lists
- `pass_threshold`: a number from 0 through 100
- `forbidden`: optional phrase rules, with optional reason and hard-fail setting

The loader rejects malformed scenario structures, missing required fields, non-positive or non-finite weights, invalid thresholds, and invalid indicator entries.

## Output

The CLI prints a JSON report containing the scenario identifier and title, numeric score, pass threshold, status, hard-fail state, criterion-level matched and missing indicators, flags, and limitations.

## Project layout

- `talas.py` — evaluation engine, validation, and CLI
- `scenarios.json` — editable rubric and 12 illustrative scenarios
- `tests/test_talas.py` — automated unit tests
- `.github/workflows/tests.yml` — continuous integration test matrix
- `PORTFOLIO.md` — portfolio inventory and development roadmap

## Validation

GitHub Actions runs the unit test suite on Python 3.10, 3.11, 3.12, and 3.13. The recorded workflow run for the current CI setup completed successfully on all four versions.

[View the successful workflow run](https://github.com/kuyarigs/talas-ai-evaluation-framework/actions/runs/52670364563).

## Limitations and responsible use

TALAS is a transparent lexical baseline, not a semantic evaluator. Phrase matches do not establish factual accuracy, relevance, completeness, reasoning quality, or policy compliance. A response may match indicators while still being misleading or wrong. Human review is required for nuanced or high-stakes judgments.

The bundled scenarios are illustrative starter fixtures. They are not an official Aribase rubric, and their scores must not be presented as official assessment results. Replace or adapt them only when the applicable assessment instructions and rights permit.

## Aribase-specific next step

Use the exact assessment instructions and official criteria, if provided and permitted, to design a clearly separated assessment configuration. Do not infer or claim that the starter scenarios represent Aribase requirements.

## License and ownership

No license has been added yet. All rights and ownership questions should be resolved by the repository owner before choosing a license or accepting third-party licensing terms.
