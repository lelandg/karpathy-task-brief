from __future__ import annotations

import tarfile
from pathlib import Path

import pytest

from karpathy_task_brief.cli import main
from karpathy_task_brief.pack import pack_claude_config


def test_pack_creates_archive_with_claude_files(tmp_path: Path) -> None:
    (tmp_path / "CLAUDE.md").write_text("project guidance\n")
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "settings.json").write_text('{"permissions": {}}\n')

    result = pack_claude_config(tmp_path)

    assert result.archive_path.exists()
    with tarfile.open(result.archive_path, "r:gz") as archive:
        names = archive.getnames()

    assert "CLAUDE.md" in names
    assert ".claude/settings.json" in names


def test_pack_skips_env_like_files(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / ".env").write_text("SECRET=1\n")
    (tmp_path / "CLAUDE.md").write_text("project guidance\n")

    result = pack_claude_config(tmp_path)

    assert ".claude/.env" in result.skipped_files
    with tarfile.open(result.archive_path, "r:gz") as archive:
        names = archive.getnames()

    assert ".claude/.env" not in names


def test_pack_raises_when_no_claude_config_exists(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        pack_claude_config(tmp_path)


def test_cli_pack_command_writes_archive_to_requested_output_path(tmp_path: Path) -> None:
    (tmp_path / "CLAUDE.md").write_text("project guidance\n")
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "settings.json").write_text('{"permissions": {}}\n')
    output_path = tmp_path / "dist" / "bundle.tar.gz"

    exit_code = main(["pack-claude", "-d", str(tmp_path), "-o", str(output_path)])

    assert exit_code == 0
    assert output_path.exists()
