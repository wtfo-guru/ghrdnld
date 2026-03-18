"""Product module for ghrdnl package."""

from typing import Optional


class Product:
    org: str
    repo: str
    name: Optional[str]
    deb_pattern: Optional[str]
    rpm_pattern: Optional[str]
    codenames: Optional[list[str]]
