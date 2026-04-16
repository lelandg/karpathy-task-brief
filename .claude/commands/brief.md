When the user asks for coding help in this project, first produce or refine a task brief before implementation.

Checklist:
1. Restate the raw request.
2. Surface assumptions to confirm.
3. Suggest the simpler path if the request is drifting toward overengineering.
4. Define surgical change boundaries.
5. Define step → verification pairs.
6. State success criteria.

If the `karpathy-task-brief` CLI is available, prefer:

```bash
PYTHONPATH=src python -m karpathy_task_brief.cli brief "$ARGUMENTS"
```

Then edit or expand the generated markdown only if the request needs more project-specific detail.
