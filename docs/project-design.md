# Project Design: `karpathy-task-brief`

## Why this project exists
The upstream repo is a useful behavioral prompt pack, but it stays at the level of guidance. This project turns that guidance into a deterministic workflow artifact: a task brief.

The brief is not trying to out-think the engineer. It is a forcing function.

## Core idea
Given a rough coding request like:

> Fix the login bug

The CLI generates a markdown brief with:
- assumptions to confirm
- a simpler path / pushback section
- surgical change boundaries
- step → verification pairs
- explicit success criteria

That structure is the product.

## Mapping features to the four principles

### Think Before Coding → assumptions section
The CLI always includes `Assumptions to Confirm`. That prevents the request from going straight from English to code without a pause for interpretation.

### Simplicity First → simpler path and simplicity checklist
The CLI always includes a short pushback section and a checklist that asks whether the implementation can be made smaller and more direct.

### Surgical Changes → touch / do-not-touch boundaries
The CLI always asks the operator to define what can change and what must stay alone. That gives the eventual diff a visible boundary before coding starts.

### Goal-Driven Execution → step → verification pairs and success criteria
The CLI pre-fills deterministic verification flows based on task type:
- bugfix → reproduce, minimally fix, re-run nearby tests
- feature → failing acceptance test, minimal implementation, regression run
- refactor → lock behavior first, then simplify
- optimization → record baseline, optimize, re-measure

## Why the implementation is deliberately plain
- stdlib only
- no LLM dependency
- no network calls
- no plugin system
- one markdown output format

That constraint is intentional. If a tool about simplicity immediately turns into a dependency snowstorm, the joke writes itself.

## Claude Code config packaging
The project also includes `pack-claude`, which archives project-local Claude Code config (`CLAUDE.md` and `.claude/`) into a tarball while skipping obvious secret-shaped files.

This answers the operational part of the request: if the project gains Claude Code config, it can be packed up and reused without hand-copying files.
