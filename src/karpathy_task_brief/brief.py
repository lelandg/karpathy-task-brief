"""Brief generation for karpathy-task-brief."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

MAX_TITLE_LENGTH = 60
SIMPLICITY_CHECKS = [
    "Is there a simpler implementation with fewer moving parts?",
    "Am I adding behavior that was not requested?",
    "Does every changed line trace back to the request?",
]

TASK_TEMPLATES = {
    "fix": {
        "assumptions": [
            "The bug can be reproduced reliably before changing code.",
            "The expected behavior is known and agreed on.",
            "A minimal regression test can capture the issue.",
        ],
        "simpler_path": "Prefer the smallest fix that restores the expected behavior before considering refactors.",
        "touch": [
            "The code path that reproduces the bug.",
            "Focused regression tests for the failing behavior.",
        ],
        "do_not_touch": [
            "Adjacent modules unless the bug crosses that boundary.",
            "Style, comments, and unrelated cleanup.",
        ],
        "steps": [
            ("Reproduce the bug with a focused test or script.", "The reproduction fails for the current behavior."),
            ("Implement the smallest code change that fixes the failing path.", "The focused regression now passes."),
            ("Run nearby tests to confirm there is no collateral damage.", "Related tests still pass without new failures."),
        ],
        "success_criteria": [
            "The original failure is reproducible before the fix and gone afterward.",
            "A regression test covers the bug.",
            "No unrelated code paths changed without a direct reason.",
        ],
    },
    "add": {
        "assumptions": [
            "The requested behavior is specific enough to implement without inventing new product scope.",
            "The smallest acceptable interface is known.",
            "Success can be proven with a focused test or example.",
        ],
        "simpler_path": "Implement the narrowest version that satisfies the request and defer optional flexibility.",
        "touch": [
            "Only the files needed for the new behavior.",
            "Tests or examples that prove the feature works.",
        ],
        "do_not_touch": [
            "Unrelated refactors or API cleanups.",
            "Future-proof configuration that nobody asked for.",
        ],
        "steps": [
            ("Write a focused acceptance test for the new behavior.", "The new test fails before implementation."),
            ("Implement the smallest feature that makes the acceptance test pass.", "The focused feature test now passes."),
            ("Run relevant existing tests for nearby behavior.", "Existing coverage remains green."),
        ],
        "success_criteria": [
            "The new behavior is covered by a focused test or example.",
            "The implementation does not add speculative options or abstractions.",
            "Nearby behavior still works as before.",
        ],
    },
    "refactor": {
        "assumptions": [
            "Behavior should remain unchanged unless stated otherwise.",
            "Existing tests are good enough to lock current behavior or can be tightened first.",
            "The refactor target is small enough to verify incrementally.",
        ],
        "simpler_path": "Prefer a local cleanup with behavior locked by tests instead of a broad redesign.",
        "touch": [
            "The smallest code region that needs cleanup.",
            "Tests that prove behavior is preserved.",
        ],
        "do_not_touch": [
            "Feature behavior, external APIs, and unrelated modules.",
            "Formatting or naming churn outside the target area.",
        ],
        "steps": [
            ("Lock current behavior with focused tests before refactoring.", "Behavior is captured by passing pre-refactor tests."),
            ("Refactor the smallest coherent unit.", "Focused tests still pass after the cleanup."),
            ("Run nearby regression coverage.", "No behavior changes are introduced."),
        ],
        "success_criteria": [
            "Behavior stays the same while the code gets simpler or clearer.",
            "Existing callers do not need to change unless requested.",
            "The diff stays tightly scoped to the refactor target.",
        ],
    },
    "optimize": {
        "assumptions": [
            "The performance metric that matters is known (latency, throughput, memory, etc.).",
            "A baseline can be measured before optimizing.",
            "Correctness checks exist so speedups do not break behavior.",
        ],
        "simpler_path": "Start with measurement and the least invasive optimization before changing architecture.",
        "touch": [
            "The hot path and the measurement harness.",
            "Correctness checks that guard the optimized path.",
        ],
        "do_not_touch": [
            "Large rewrites without evidence.",
            "Secondary cleanup unrelated to the measured bottleneck.",
        ],
        "steps": [
            ("Capture the current baseline for the target metric.", "Baseline metric is recorded and repeatable."),
            ("Implement the smallest optimization aimed at the measured bottleneck.", "The target metric improves while behavior stays correct."),
            ("Re-run the measurement and nearby correctness checks.", "Improvement is confirmed without regressions."),
        ],
        "success_criteria": [
            "The chosen metric improves against a recorded baseline.",
            "Correctness checks still pass after the optimization.",
            "The change is justified by measurement, not guesswork.",
        ],
    },
    "general": {
        "assumptions": [
            "The request may still need clarification before code changes begin.",
            "A smaller initial milestone probably exists.",
            "Success should be expressed in concrete checks, not vibes.",
        ],
        "simpler_path": "Rewrite the request into a smaller, testable slice before implementing anything.",
        "touch": [
            "Only the area required by the clarified goal.",
            "Verification artifacts that prove the result.",
        ],
        "do_not_touch": [
            "Anything outside the clarified goal.",
            "Convenience refactors or stylistic churn.",
        ],
        "steps": [
            ("Clarify the exact outcome and restate it as a concrete goal.", "The goal is specific enough to verify."),
            ("Pick the smallest implementation slice that proves the goal.", "A focused check or test captures the desired outcome."),
            ("Verify the result and stop when the requested goal is met.", "The requested outcome is demonstrably satisfied."),
        ],
        "success_criteria": [
            "The result can be verified with a concrete check.",
            "The implementation does not wander beyond the agreed scope.",
            "Ambiguities are surfaced instead of guessed away.",
        ],
    },
}


@dataclass
class Brief:
    raw_request: str
    title: str
    created: str
    task_kind: str
    assumptions: list[str]
    simpler_path: str
    touch: list[str]
    do_not_touch: list[str]
    steps: list[tuple[str, str]]
    simplicity_checks: list[str]
    success_criteria: list[str]

    @classmethod
    def from_request(cls, raw_request: str) -> "Brief":
        normalized = raw_request.strip()
        kind = infer_task_kind(normalized)
        template = TASK_TEMPLATES[kind]
        return cls(
            raw_request=raw_request,
            title=_extract_title(normalized),
            created=datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
            task_kind=kind,
            assumptions=list(template["assumptions"]),
            simpler_path=template["simpler_path"],
            touch=list(template["touch"]),
            do_not_touch=list(template["do_not_touch"]),
            steps=list(template["steps"]),
            simplicity_checks=list(SIMPLICITY_CHECKS),
            success_criteria=list(template["success_criteria"]),
        )

    def to_markdown(self) -> str:
        assumptions = _render_bullets(self.assumptions)
        touch = _render_bullets(self.touch)
        do_not_touch = _render_bullets(self.do_not_touch)
        simplicity_checks = _render_checklist(self.simplicity_checks)
        steps = "\n".join(
            f"{index}. {step} → verify: {check}"
            for index, (step, check) in enumerate(self.steps, start=1)
        )
        success_criteria = _render_bullets(self.success_criteria)

        lines = [
            f"# Task Brief: {self.title}",
            "",
            f"- Created: {self.created}",
            f"- Task kind: {self.task_kind}",
            "",
            "## Raw Request",
            "```text",
            self.raw_request,
            "```",
            "",
            "## Assumptions to Confirm",
            assumptions,
            "",
            "## Simpler Path / Pushback",
            self.simpler_path,
            "",
            "## Surgical Change Boundaries",
            "**Touch:**",
            touch,
            "",
            "**Do NOT touch:**",
            do_not_touch,
            "",
            "## Steps → Verification",
            steps,
            "",
            "## Simplicity Check",
            simplicity_checks,
            "",
            "## Success Criteria",
            success_criteria,
        ]
        return "\n".join(lines) + "\n"


def infer_task_kind(raw_request: str) -> str:
    lowered = raw_request.lower()
    if any(keyword in lowered for keyword in ("fix", "bug", "broken", "crash", "regression")):
        return "fix"
    if any(keyword in lowered for keyword in ("add", "create", "implement", "build")):
        return "add"
    if any(keyword in lowered for keyword in ("refactor", "cleanup", "clean up", "simplify")):
        return "refactor"
    if any(keyword in lowered for keyword in ("optimize", "performance", "faster", "latency", "throughput")):
        return "optimize"
    return "general"


def _extract_title(raw_request: str) -> str:
    if not raw_request:
        return "Untitled request"

    first_line = raw_request.splitlines()[0].strip()
    if first_line.endswith((".", "?", "!")):
        first_line = first_line[:-1]
    if len(first_line) <= MAX_TITLE_LENGTH:
        return first_line
    return first_line[: MAX_TITLE_LENGTH - 3].rstrip() + "..."


def _render_bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def _render_checklist(items: list[str]) -> str:
    return "\n".join(f"- [ ] {item}" for item in items)
