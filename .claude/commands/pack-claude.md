Archive the project-local Claude Code configuration safely.

Steps:
1. Confirm the archive target path.
2. Pack only `CLAUDE.md` and `.claude/` from the project.
3. Exclude `.env`, `.pem`, `.key`, and secret-shaped files.
4. Report the resulting archive path and what was included.

Preferred command:

```bash
PYTHONPATH=src python -m karpathy_task_brief.cli pack-claude -d . -o dist/claude-config-karpathy-task-brief.tar.gz
```
