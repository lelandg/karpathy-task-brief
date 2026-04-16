set shell := ["bash", "-cu"]

brief:
    PYTHONPATH=src python -m karpathy_task_brief.cli brief "Fix the login bug"

test:
    python -m pytest -q

pack-claude:
    PYTHONPATH=src python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz
