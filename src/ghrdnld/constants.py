"""Constants module for ghrdnl package."""

from os import PathLike
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    BasePathLike = PathLike[Any]  # type: ignore[explicit-any]
else:
    BasePathLike = PathLike

PathSpec = str | Path | BasePathLike

VERSION = "0.1.0-dev0"
HOME_DIR = Path.home()
DEFAULT_DIR_MODE = 0o755
