"""Core domain logic, kept independent from the CLI and I/O layers."""

from __future__ import annotations

from .config import Settings

DEFAULT_TARGET = "world"


def greet(name: str | None = None, *, settings: Settings | None = None) -> str:
    """Return a greeting message for ``name``."""
    config = settings if settings is not None else Settings()
    target = (name or "").strip() or DEFAULT_TARGET
    return f"{config.greeting}, {target}!"
