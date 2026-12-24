"""Application settings, read from environment variables with safe defaults."""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass

DEFAULT_APP_NAME = "just_create"
DEFAULT_GREETING = "Hello"

_TRUTHY = {"1", "true", "yes", "on"}
_FALSY = {"0", "false", "no", "off"}


def _as_bool(value: str | None, *, default: bool = False) -> bool:
    """Parse a human-friendly boolean string (``1/true/yes/on``)."""
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in _TRUTHY:
        return True
    if normalized in _FALSY:
        return False
    return default


@dataclass(frozen=True, slots=True)
class Settings:
    """Immutable application settings."""

    app_name: str = DEFAULT_APP_NAME
    greeting: str = DEFAULT_GREETING
    debug: bool = False

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> Settings:
        """Build settings from ``env`` (defaults to ``os.environ``)."""
        source = os.environ if env is None else env
        return cls(
            app_name=source.get("JUST_CREATE_APP_NAME", DEFAULT_APP_NAME),
            greeting=source.get("JUST_CREATE_GREETING", DEFAULT_GREETING),
            debug=_as_bool(source.get("JUST_CREATE_DEBUG")),
        )
