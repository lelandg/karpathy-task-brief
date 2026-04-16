"""Claude config packing for karpathy-task-brief."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import tarfile

SECRET_FILENAMES = {".env", ".env.local", ".env.production", ".env.development"}
SECRET_SUFFIXES = {".pem", ".key"}
SECRET_PREFIXES = ("secrets",)
SKIP_DIR_PARTS = {"projects"}


@dataclass
class PackResult:
    archive_path: Path
    included_files: list[str]
    skipped_files: list[str]
    total_bytes: int


def pack_claude_config(project_dir: Path, output: Path | None = None) -> PackResult:
    project_root = project_dir.resolve()
    candidates: list[tuple[Path, str]] = []

    claude_md = project_root / "CLAUDE.md"
    if claude_md.is_file():
        candidates.append((claude_md, "CLAUDE.md"))

    claude_dir = project_root / ".claude"
    if claude_dir.exists():
        for path in sorted(claude_dir.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(project_root).as_posix()
            if _should_skip(path, relative):
                continue
            candidates.append((path, relative))

    if not candidates:
        raise FileNotFoundError("No project-local Claude config found")

    archive_path = output or _default_output_path(project_root)
    archive_path.parent.mkdir(parents=True, exist_ok=True)

    included_files: list[str] = []
    skipped_files = _collect_skipped_files(project_root)
    total_bytes = 0

    with tarfile.open(archive_path, "w:gz") as archive:
        for file_path, arcname in candidates:
            archive.add(file_path, arcname=arcname)
            included_files.append(arcname)
            total_bytes += file_path.stat().st_size

    return PackResult(
        archive_path=archive_path,
        included_files=included_files,
        skipped_files=sorted(skipped_files),
        total_bytes=total_bytes,
    )


def _default_output_path(project_root: Path) -> Path:
    stamp = datetime.now().strftime("%Y%m%d")
    return project_root / "dist" / f"claude-config-{project_root.name}-{stamp}.tar.gz"


def _collect_skipped_files(project_root: Path) -> set[str]:
    skipped: set[str] = set()
    claude_dir = project_root / ".claude"
    if not claude_dir.exists():
        return skipped
    for path in claude_dir.rglob("*"):
        if path.is_file():
            relative = path.relative_to(project_root).as_posix()
            if _should_skip(path, relative):
                skipped.add(relative)
    return skipped


def _should_skip(path: Path, relative: str) -> bool:
    if any(part in SKIP_DIR_PARTS for part in path.parts):
        return True
    name = path.name.lower()
    if name in SECRET_FILENAMES:
        return True
    if path.suffix.lower() in SECRET_SUFFIXES:
        return True
    if any(name.startswith(prefix) for prefix in SECRET_PREFIXES):
        return True
    return False
