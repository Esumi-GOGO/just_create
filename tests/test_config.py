"""Tests for environment-driven settings."""

from __future__ import annotations

import dataclasses

import pytest

from just_create.config import Settings


def test_defaults() -> None:
    settings = Settings.from_env({})
    assert settings == Settings(app_name="just_create", greeting="Hello", debug=False)


def test_reads_environment() -> None:
    settings = Settings.from_env(
        {
            "JUST_CREATE_APP_NAME": "demo",
            "JUST_CREATE_GREETING": "Bonjour",
            "JUST_CREATE_DEBUG": "true",
        }
    )
    assert settings.app_name == "demo"
    assert settings.greeting == "Bonjour"
    assert settings.debug is True


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1", True),
        ("TRUE", True),
        ("yes", True),
        ("on", True),
        ("0", False),
        ("false", False),
        ("", False),
        ("maybe", False),
    ],
)
def test_debug_flag_parsing(raw: str, expected: bool) -> None:
    assert Settings.from_env({"JUST_CREATE_DEBUG": raw}).debug is expected


def test_settings_are_immutable() -> None:
    settings = Settings()
    with pytest.raises(dataclasses.FrozenInstanceError):
        settings.greeting = "Hey"  # type: ignore[misc]
