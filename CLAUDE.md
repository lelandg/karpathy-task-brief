# Project Claude Guidance

This project exists to operationalize four Karpathy-inspired rules for agentic coding.

## 1. Think Before Coding
- Surface assumptions instead of silently guessing.
- If a request is ambiguous, rewrite it into a verifiable goal before changing code.
- Prefer explicit tradeoffs over vague confidence.

## 2. Simplicity First
- Keep the implementation stdlib-first and local-first.
- Do not add network calls, LLM dependencies, plugin systems, or extra output formats unless a testable requirement appears.
- If a helper or dataclass feels speculative, remove it.

## 3. Surgical Changes
- Touch only the files needed for the current task.
- Do not do drive-by formatting, comment rewrites, or unrelated cleanup.
- Every changed line should trace to the request or to tests required by the request.

## 4. Goal-Driven Execution
- Write tests before implementation for behavior changes.
- Express work as step → verification pairs.
- For bugfixes, reproduce first. For features, add an acceptance test first. For optimization, measure before and after.

## Project Commands
- `python -m pytest -q`
- `PYTHONPATH=src python -m karpathy_task_brief.cli brief "Fix the login bug"`
- `PYTHONPATH=src python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz`
