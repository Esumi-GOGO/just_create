"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from just_create.config import Settings


@pytest.fixture
def settings() -> Settings:
    """A deterministic Settings instance for tests."""
    return Settings(app_name="just_create", greeting="Hi", debug=False)
