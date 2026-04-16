# karpathy-task-brief

A tiny local-first Python CLI that turns rough coding requests into structured execution briefs and packages project-local Claude Code config.

It was built after studying:
- Andrej Karpathy's Jan 26, 2026 X post on agentic coding workflow shifts and LLM failure modes
- Forrest Chang's `andrej-karpathy-skills` repo, which packages those observations into reusable Claude guidance

## Why this exists
The upstream repo is good at describing how agents should behave:
- surface assumptions
- keep implementations simple
- make surgical diffs
- work toward verifiable goals

This project makes those ideas harder to skip by generating a concrete markdown brief before coding starts.

## Features
- `brief` — convert a rough coding request into a structured execution brief
- `pack-claude` — archive project-local Claude Code config into a `.tar.gz`
- project-local `CLAUDE.md` and slash-command docs that mirror the same workflow

## Install
From the project root:

```bash
python -m pip install -e .
```

## Usage

### Generate a brief
```bash
PYTHONPATH=src python -m karpathy_task_brief.cli brief "Fix the login bug"
```

### Read the request from a file
```bash
PYTHONPATH=src python -m karpathy_task_brief.cli brief -f request.txt -o brief.md
```

### Pack project-local Claude config
```bash
PYTHONPATH=src python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz
```

## Example output shape
The generated markdown includes:
- raw request
- assumptions to confirm
- simpler path / pushback
- surgical change boundaries
- step → verification pairs
- simplicity checklist
- success criteria

## Development

### Commands
```bash
just test
just brief
just pack-claude
```

### Run tests
```bash
python -m pytest -q
```

## Docs
- `docs/source-study.md` — study notes from the X post and upstream repo
- `docs/project-design.md` — how this project maps features to the four principles
- `docs/plans/2026-04-16-karpathy-task-brief.md` — implementation plan used to build the project

## Notes
This project is intentionally small and deterministic. It is not an LLM wrapper. It is a forcing function for clearer task setup.
