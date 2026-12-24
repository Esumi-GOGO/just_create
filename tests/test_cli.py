"""Tests for the command-line interface."""

from __future__ import annotations

import pytest

from just_create import __version__
from just_create.cli import main


def test_prints_default_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == "Hello, world!"


def test_accepts_name_and_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Ada", "--greeting", "Hi"]) == 0
    assert capsys.readouterr().out.strip() == "Hi, Ada!"


def test_reads_environment(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("JUST_CREATE_GREETING", "Bonjour")
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == "Bonjour, world!"


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])
    assert exc_info.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_debug_flag_emits_logs(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Ada", "--debug"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, Ada!"
    assert "DEBUG" in captured.err
