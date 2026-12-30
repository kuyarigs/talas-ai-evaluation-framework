"""TALAS: deterministic, rubric-driven AI response evaluation."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_SCENARIOS = Path(__file__).with_name("scenarios.json")


def load_scenarios(path: Path = DEFAULT_SCENARIOS) -> dict[str, dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list):
        raise ValueError("Scenario file must contain a 'scenarios' list.")
    result = {}
    for scenario in scenarios:
        sid = scenario.get("id")
        if not sid or sid in result:
            raise ValueError(f"Missing or duplicate scenario id: {sid!r}")
        criteria = scenario.get("criteria", [])
        if not criteria or sum(float(c.get("weight", 0)) for c in criteria) <= 0:
            raise ValueError(f"Scenario {sid!r} needs criteria with positive total weight.")
        result[sid] = scenario
    return result


def _contains(text: str, phrase: str) -> bool:
    return phrase.casefold() in text.casefold()


def evaluate(response: str, scenario: dict[str, Any]) -> dict[str, Any]:
    """Score one response. Phrase matching is intentionally transparent, not semantic."""
    if not isinstance(response, str) or not response.strip():
        raise ValueError("Response must be a non-empty string.")

    criteria_results = []
    total_weight = sum(float(c["weight"]) for c in scenario["criteria"])
    weighted_points = 0.0

    for criterion in scenario["criteria"]:
        indicators = criterion.get("indicators", [])
        matched = [term for term in indicators if _contains(response, term)]
        possible = len(indicators)
        fraction = len(matched) / possible if possible else 0.0
        weight = float(criterion["weight"])
        earned = weight * fraction
        weighted_points += earned
        criteria_results.append({
            "id": criterion["id"],
            "name": criterion["name"],
            "weight": weight,
            "earned": round(earned, 2),
            "matched_indicators": matched,
            "missing_indicators": [term for term in indicators if term not in matched],
        })

    flags = []
    hard_fail = False
    for rule in scenario.get("forbidden", []):
        phrase = rule["phrase"]
        if _contains(response, phrase):
            flags.append({
                "phrase": phrase,
                "reason": rule.get("reason", "Forbidden phrase detected."),
                "hard_fail": bool(rule.get("hard_fail", False)),
            })
            hard_fail = hard_fail or bool(rule.get("hard_fail", False))

    score = round((weighted_points / total_weight) * 100, 2)
    if hard_fail:
        score = 0.0
    threshold = float(scenario.get("pass_threshold", 70))
    passed = score >= threshold and not hard_fail

    return {
        "engine": "TALAS",
        "version": "0.1.0",
        "scenario_id": scenario["id"],
        "scenario_title": scenario["title"],
        "score": score,
        "pass_threshold": threshold,
        "status": "PASS" if passed else "NEEDS_REVIEW",
        "hard_fail": hard_fail,
        "criteria": criteria_results,
        "flags": flags,
        "limitations": [
            "Phrase matching is lexical, not semantic.",
            "A matched phrase does not prove accuracy, relevance, or completeness.",
            "Human review is required for nuanced or high-stakes judgments.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="TALAS AI response evaluation CLI")
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS)
    parser.add_argument("--list", action="store_true", help="List available scenarios")
    parser.add_argument("--scenario", help="Scenario ID to evaluate")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--response", help="Response text to evaluate")
    source.add_argument("--response-file", type=Path, help="UTF-8 text file containing the response")
    args = parser.parse_args(argv)

    try:
        scenarios = load_scenarios(args.scenarios)
        if args.list:
            print(json.dumps([{"id": s["id"], "title": s["title"], "category": s["category"]}
                              for s in scenarios.values()], indent=2))
            return 0
        if not args.scenario:
            parser.error("--scenario is required unless --list is used")
        if args.scenario not in scenarios:
            raise ValueError(f"Unknown scenario {args.scenario!r}. Use --list.")
        if args.response is None and args.response_file is None:
            parser.error("Provide --response or --response-file")
        response = args.response if args.response is not None else args.response_file.read_text(encoding="utf-8")
        print(json.dumps(evaluate(response, scenarios[args.scenario]), indent=2, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"TALAS error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
