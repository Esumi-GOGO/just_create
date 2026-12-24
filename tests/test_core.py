"""Tests for the core domain logic."""

from __future__ import annotations

from just_create.config import Settings
from just_create.core import greet


def test_greet_default() -> None:
    assert greet() == "Hello, world!"


def test_greet_with_name() -> None:
    assert greet("Ada") == "Hello, Ada!"


def test_greet_blank_name_falls_back_to_default() -> None:
    assert greet("   ") == "Hello, world!"


def test_greet_uses_settings(settings: Settings) -> None:
    assert greet("Ada", settings=settings) == "Hi, Ada!"
