#!/usr/bin/env python3
"""Design-card gate: no estimation while the design is unidentified or undecided.

Why this exists
---------------
A pre-registration lock records *which* specification was planned. It does not ask
whether that design can identify anything. The identification-strategy skill answers
that question before Stage 3 and leaves a card, `00_meta/design_card.json`, whose
verdict is one of:

    proceed | proceed-with-limits | need-facts | not-identified

This gate makes the verdict binding:

  - `need-facts` blocks Stage 2.5: a missing fact decides the design, so get it first;
  - `not-identified` blocks causal estimation. A run may go on only as a descriptive
    study, i.e. with `primary_design: descriptive` in the pre-registration;
  - a card that lets the run proceed must carry its assumption, comparison, claim limit,
    and diagnostics that each say what happens if they fail;
  - the pre-registered `primary_design` must be the card's design. Changing design after
    the card is a decision to record on a new card, not a silent switch.

The card is optional: a workspace without one gets an INFO line, not a failure, because
the skill that writes it may not be installed. The gate checks the record, not the
economics; it cannot tell whether an identifying assumption is true.

Usage:
    python3 check_design_card.py <workspace> [--json]
    python3 check_design_card.py --selftest

Exit code is non-zero iff a FAIL is found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

FAIL, WARN, INFO, OKAY = "FAIL", "WARN", "INFO", "OK"

REL_CARD = "00_meta/design_card.json"
REL_PREREG = "00_meta/preregistration.md"
GO = ("proceed", "proceed-with-limits")
VERDICTS = (*GO, "need-facts", "not-identified")
REQUIRED = ("question", "estimand", "design", "comparison", "identifying_assumption", "untestable",
            "diagnostics", "claim_limit")

# Card design id -> how a pre-registration may name the same design.
SAME_DESIGN = {
    "experiment": r"\b(rct|experiment|randomi[sz]ed)",
    "encouragement-iv": r"\b(iv|2sls|encouragement|instrument)",
    "iv": r"\b(iv|2sls|instrument)",
    "shift-share": r"\b(iv|shift.?share|bartik)",
    "rd": r"\b(rdd?|regression.discontinuity)\b",
    "geographic-rd": r"\b(rdd?|regression.discontinuity|geographic|border)",
    "diff-in-disc": r"\b(rdd?|diff.?in.?disc|difference.in.discontinuit)",
    "kink": r"\b(rkd?|kink)",
    "did": r"\b(did|dd|difference.in.differences|event.?study)",
    "triple-diff": r"\b(ddd|triple.?diff|did)",
    "dose-did": r"\b(did|dose|exposure|continuous)",
    "synthetic-control": r"\b(scm?|sdid|synth)",
    "selection-on-observables": r"\b(ols|psm|ipw|dml|match|weight|observables|unconfounded)",
    "rd-in-time": r"\b(rdit|rdd?|discontinuity in time)",
    "interrupted-time-series": r"\b(its|interrupted|time.?series)",
}


def primary_design(workspace: Path) -> str | None:
    """The pre-registered design, or None if there is no filled-in value yet."""
    path = workspace / REL_PREREG
    if not path.exists():
        return None
    m = re.search(r"(?m)^-\s*primary_design:\s*(.*?)\s*(?:<!--.*-->)?\s*$", path.read_text(encoding="utf-8"))
    value = m.group(1).strip() if m else ""
    return value if value and "<" not in value else None


def audit(workspace: Path) -> list[tuple[str, str]]:
    path = workspace / REL_CARD
    if not path.exists():
        return [(INFO, f"no {REL_CARD}: identification was not screened before the design lock")]
    try:
        card = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [(FAIL, f"{REL_CARD} cannot be read: {exc}")]
    if not isinstance(card, dict):
        return [(FAIL, f"{REL_CARD} must be a JSON object")]

    verdict, design, planned = card.get("verdict"), card.get("design"), primary_design(workspace)
    if verdict not in VERDICTS:
        return [(FAIL, f"verdict {verdict!r} is not one of {', '.join(VERDICTS)}")]
    if verdict == "need-facts":
        asks = card.get("open_questions") or ["(none listed)"]
        return [(FAIL, f"the design is still undecided; settle first: {'; '.join(map(str, asks))}")]
    if verdict == "not-identified":
        if planned and planned.lower().startswith("descriptive"):
            return [(OKAY, "not identified; the run is registered as descriptive, so no causal claim may follow")]
        return [(FAIL, "the card says the effect is not identified: change the data, variation or comparison and "
                       "screen again, or register `primary_design: descriptive`")]

    out: list[tuple[str, str]] = []
    for field in REQUIRED:
        if not card.get(field):
            out.append((FAIL, f"card allows estimation but '{field}' is empty"))
    diagnostics = card.get("diagnostics")
    for i, d in enumerate(diagnostics if isinstance(diagnostics, list) else [], 1):
        if not (isinstance(d, dict) and d.get("check") and d.get("if_fails")):
            out.append((FAIL, f"diagnostic {i} does not say what is checked and what happens if it fails"))
    variables = card.get("variables")
    controls = variables.get("controls") if isinstance(variables, dict) else None
    for name, timing in (controls.items() if isinstance(controls, dict) else ()):
        if timing != "before":
            out.append((FAIL, f"control '{name}' is not settled as pre-treatment (timing: {timing})"))
    if design and design not in SAME_DESIGN:
        out.append((FAIL, f"unknown design id {design!r}"))
    elif design and planned and not re.search(SAME_DESIGN[design], planned, re.I):
        out.append((FAIL, f"pre-registered design '{planned}' is not the card's design '{design}': "
                          "write a new card or correct the plan"))
    elif not planned:
        out.append((INFO, "no pre-registered primary_design to compare with yet"))
    if verdict == "proceed-with-limits":
        out.append((WARN, f"limit to carry into the paper: {card.get('claim_limit') or '(missing)'}"))
    if card.get("estimates_already_seen") is True:
        out.append((WARN, "estimates were seen before the design was chosen: use the retrospective route"))
    if not any(level == FAIL for level, _ in out):
        out.append((OKAY, f"design card allows estimation: {design} ({verdict})"))
    return out


def _selftest() -> int:
    good = {"question": "q", "estimand": "ATT", "design": "did", "verdict": "proceed-with-limits", "comparison": "c",
            "identifying_assumption": "a", "untestable": "u", "claim_limit": "l",
            "diagnostics": [{"check": "event study", "if_fails": "restrict the sample"}],
            "variables": {"controls": {"size_2010": "before"}}}
    cases: list[tuple[str, dict | str | None, str | None, int]] = [
        ("no card is allowed", None, "DiD", 0),
        ("a good card passes", good, "DiD", 0),
        ("event study is the same family", good, "event-study", 0),
        ("an unfilled plan is not compared", good, "<DiD | IV>", 0),
        ("a silent design switch fails", good, "IV", 1),
        ("need-facts blocks", {**good, "verdict": "need-facts", "open_questions": ["who chose?"]}, "DiD", 1),
        ("not-identified blocks a causal plan", {**good, "verdict": "not-identified", "design": "none"}, "DiD", 1),
        ("not-identified allows a descriptive plan", {**good, "verdict": "not-identified", "design": "none"}, "descriptive", 0),
        ("missing assumption fails", {**good, "identifying_assumption": ""}, "DiD", 1),
        ("diagnostic without a consequence fails", {**good, "diagnostics": [{"check": "x"}]}, "DiD", 1),
        ("post-treatment control fails", {**good, "variables": {"controls": {"exports": "after"}}}, "DiD", 1),
        ("unknown design fails", {**good, "design": "psm-did"}, "DiD", 1),
        ("unknown verdict fails", {**good, "verdict": "fine"}, "DiD", 1),
        ("broken JSON fails", "{", "DiD", 1),
    ]
    with tempfile.TemporaryDirectory(prefix="designcard-selftest-") as tmp:
        for i, (name, card, plan, want) in enumerate(cases):
            ws = Path(tmp) / f"ws{i}"
            (ws / "00_meta").mkdir(parents=True)
            if card is not None:
                (ws / REL_CARD).write_text(card if isinstance(card, str) else json.dumps(card), encoding="utf-8")
            if plan:
                (ws / REL_PREREG).write_text(f"## Lock Status\n\n- primary_design: {plan}\n", encoding="utf-8")
            got = sum(level == FAIL for level, _ in audit(ws))
            if got != want:
                print(f"selftest FAIL: {name}: expected {want} FAIL(s), got {got}: {audit(ws)}")
                return 1
    print(f"selftest OK: design-card invariants hold on {len(cases)} cases")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("workspace", nargs="?", help="Paper-WorkFlow workspace root")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("--selftest", action="store_true", help="verify this checker on synthetic inputs")
    args = p.parse_args(argv)
    if args.selftest:
        return _selftest()
    if not args.workspace:
        p.error("workspace is required unless --selftest")
    findings = audit(Path(args.workspace))
    if args.json:
        print(json.dumps([{"level": lv, "message": m} for lv, m in findings], ensure_ascii=False, indent=2))
    else:
        for lv, m in findings:
            print(f"[{lv}] {m}")
    return 1 if any(lv == FAIL for lv, _ in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
