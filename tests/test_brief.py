from __future__ import annotations

from karpathy_task_brief.brief import Brief, infer_task_kind


def test_from_request_extracts_title_for_short_request() -> None:
    brief = Brief.from_request("Add retry logic to the HTTP client")

    assert brief.title == "Add retry logic to the HTTP client"


def test_from_request_truncates_long_title() -> None:
    raw_request = (
        "Optimize the background image pipeline so it stops stalling when multiple "
        "uploads arrive at the same time and keeps the code path simple"
    )

    brief = Brief.from_request(raw_request)

    assert brief.title.endswith("...")
    assert len(brief.title) <= 60
    assert brief.raw_request == raw_request


def test_to_markdown_contains_required_sections() -> None:
    brief = Brief.from_request("Fix the login bug")
    markdown = brief.to_markdown()

    assert "# Task Brief: Fix the login bug" in markdown
    assert "## Raw Request" in markdown
    assert "## Assumptions to Confirm" in markdown
    assert "## Simpler Path / Pushback" in markdown
    assert "## Surgical Change Boundaries" in markdown
    assert "## Steps → Verification" in markdown
    assert "## Success Criteria" in markdown


def test_to_markdown_keeps_top_level_sections_flush_left() -> None:
    markdown = Brief.from_request("Fix the login bug").to_markdown()

    assert "\n            ## Raw Request" not in markdown
    assert "\n            ## Assumptions to Confirm" not in markdown


def test_to_markdown_includes_standard_simplicity_checks() -> None:
    markdown = Brief.from_request("Add retry logic").to_markdown()

    assert "- [ ] Is there a simpler implementation with fewer moving parts?" in markdown
    assert "- [ ] Am I adding behavior that was not requested?" in markdown
    assert "- [ ] Does every changed line trace back to the request?" in markdown


def test_infer_task_kind_distinguishes_common_request_types() -> None:
    assert infer_task_kind("Fix the login bug") == "fix"
    assert infer_task_kind("Add retry logic to uploads") == "add"
    assert infer_task_kind("Refactor the settings parser") == "refactor"
    assert infer_task_kind("Optimize search performance") == "optimize"
    assert infer_task_kind("Review the auth flow") == "general"


def test_fix_request_prefills_bug_reproduction_flow() -> None:
    brief = Brief.from_request("Fix the login bug")

    first_step, first_check = brief.steps[0]
    assert "Reproduce the bug" in first_step
    assert "fails for the current behavior" in first_check


def test_optimize_request_prefills_baseline_flow() -> None:
    brief = Brief.from_request("Optimize search latency")

    first_step, first_check = brief.steps[0]
    assert "Capture the current baseline" in first_step
    assert "Baseline metric is recorded" in first_check


def test_markdown_preserves_raw_request_verbatim() -> None:
    raw_request = "Fix login\n- keep auth API unchanged\n- add regression coverage"

    markdown = Brief.from_request(raw_request).to_markdown()

    assert raw_request in markdown
