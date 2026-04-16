# karpathy-task-brief Implementation Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Build a tiny local-first Python CLI that converts rough coding requests into structured execution briefs aligned with Karpathy-inspired agent guidance, and package any project-local Claude Code config into a reusable tarball.

**Architecture:** Keep the tool deliberately small: a pure `Brief` dataclass plus deterministic helpers for task classification and markdown rendering, a separate packer for `CLAUDE.md` and `.claude/`, and an `argparse` CLI that wires both together. Avoid network calls, LLM calls, or speculative plugin systems.

**Tech Stack:** Python 3.11, stdlib (`argparse`, `dataclasses`, `pathlib`, `tarfile`, `datetime`, `textwrap`), pytest, Justfile.

---

### Task 1: Scaffold the project

**Objective:** Create the minimal project structure and metadata for a testable Python CLI package.

**Files:**
- Create: `pyproject.toml`
- Create: `Justfile`
- Create: `src/karpathy_task_brief/__init__.py`
- Create: `src/karpathy_task_brief/cli.py`
- Create: `README.md`

**Step 1: Create the package metadata**
- Add a console script entry point: `karpathy-task-brief = karpathy_task_brief.cli:main`
- Keep dependencies empty.

**Step 2: Add a Justfile**
- `just test` → `python -m pytest -q`
- `just brief` → example CLI invocation
- `just pack-claude` → project-local pack command

**Step 3: Add a minimal CLI placeholder**
- Parse subcommands but defer real behavior to later tasks.

**Step 4: Verify structure**
Run: `python -m pytest -q`
Expected: no tests collected yet, command exits cleanly.

### Task 2: Implement brief generation with strict TDD

**Objective:** Create a deterministic markdown brief generator that maps a rough request into the four Karpathy-inspired sections.

**Files:**
- Create: `src/karpathy_task_brief/brief.py`
- Create: `tests/test_brief.py`
- Modify: `src/karpathy_task_brief/cli.py`

**Step 1: Write failing tests first**
Add tests for:
- title extraction from a short request
- title truncation for a long request
- section rendering (`Raw Request`, `Assumptions`, `Scope`, `Steps → Verification`, `Simplicity Check`, `Success Criteria`)
- task kind detection for `fix`, `add`, `refactor`, `optimize`, `general`
- kind-specific verification prompts
- exact raw request preservation in markdown output

**Step 2: Verify failure**
Run: `python -m pytest tests/test_brief.py -q`
Expected: FAIL due to missing implementation.

**Step 3: Write minimal implementation**
- Add a `Brief` dataclass.
- Add task-kind inference based on request keywords.
- Prefill assumption prompts and step/verification pairs using tiny deterministic maps.
- Render markdown with stable formatting.

**Step 4: Verify pass**
Run: `python -m pytest tests/test_brief.py -q`
Expected: PASS.

**Step 5: Verify no regressions**
Run: `python -m pytest -q`
Expected: PASS.

### Task 3: Implement Claude config packaging with strict TDD

**Objective:** Archive project-local Claude Code config safely and predictably.

**Files:**
- Create: `src/karpathy_task_brief/pack.py`
- Create: `tests/test_pack.py`
- Modify: `src/karpathy_task_brief/cli.py`

**Step 1: Write failing tests first**
Add tests for:
- packer creates a `.tar.gz` containing `CLAUDE.md` and `.claude/settings.json`
- packer skips `.env`-like files
- packer raises when no Claude config exists
- CLI command writes the archive at a requested output path

**Step 2: Verify failure**
Run: `python -m pytest tests/test_pack.py -q`
Expected: FAIL due to missing implementation.

**Step 3: Write minimal implementation**
- Walk only the allowed project-local Claude paths.
- Skip secret-shaped files (`.env`, `.pem`, `.key`, `secrets.*`).
- Create tarball and return included/skipped file metadata.

**Step 4: Verify pass**
Run: `python -m pytest tests/test_pack.py -q`
Expected: PASS.

**Step 5: Verify no regressions**
Run: `python -m pytest -q`
Expected: PASS.

### Task 4: Add project-local Claude Code config and pack it

**Objective:** Add a small CLAUDE.md + slash-command pack for the project itself, then archive it.

**Files:**
- Create: `CLAUDE.md`
- Create: `.claude/commands/brief.md`
- Create: `.claude/commands/pack-claude.md`
- Modify: `README.md`
- Create: `dist/claude-config-karpathy-task-brief.tar.gz`

**Step 1: Write the local Claude guidance**
- Keep it project-specific and aligned to the same four principles.
- Avoid global config changes.

**Step 2: Add two command docs**
- `/brief` → remind Claude to produce or refine a task brief before coding.
- `/pack-claude` → remind Claude to archive project-local config safely.

**Step 3: Pack the config**
Run: `python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz`
Expected: archive exists and contains `CLAUDE.md` and `.claude/commands/`.

### Task 5: Write study docs and usage docs

**Objective:** Document the source material, extracted concepts, and how the new project embodies them.

**Files:**
- Create: `docs/source-study.md`
- Create: `docs/project-design.md`
- Modify: `README.md`

**Step 1: Write the source study**
Include:
- key takeaways from Karpathy's post
- how the Forrest Chang repo packages them
- strengths and gaps in the upstream repo

**Step 2: Write the design doc**
Map each project feature to one of the four principles.

**Step 3: Verify docs coherence**
Run: `python -m pytest -q`
Expected: PASS.

### Task 6: Final verification

**Objective:** Confirm the project works end-to-end.

**Files:**
- Verify all created files.

**Step 1: Run the full test suite**
Run: `python -m pytest -q`
Expected: PASS.

**Step 2: Smoke-test the CLI**
Run: `python -m karpathy_task_brief.cli brief "Fix the login bug"`
Expected: markdown brief printed with all required sections.

**Step 3: Smoke-test packaging**
Run: `python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz`
Expected: archive created successfully.

**Step 4: Inspect output**
Run: `tar -tzf dist/claude-config-karpathy-task-brief.tar.gz`
Expected: only project-local Claude config files appear.
