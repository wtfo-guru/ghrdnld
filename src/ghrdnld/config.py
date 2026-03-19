"""Config module for ghrdnl package."""

import shutil
import sys
from pathlib import Path
from typing import NotRequired, Optional, TypedDict

import yaml
from loguru import logger

from ghrdnld.constants import HOME_DIR, PathSpec
from ghrdnld.errors import raise_file_not_executable_if
from ghrdnld.product import Product

DEFAULT_CONFIG_FILE = Path.home() / ".config" / "ghrdnld" / "config.yaml"


class Configuration(TypedDict):
    products: list[Product]
    gh_path: NotRequired[str]
    cache_dir_path: NotRequired[str]
    log_file_path: NotRequired[str]


class Options(TypedDict):
    debug: bool
    noop: bool
    quiet: bool
    verbose: bool


class Config:
    """Config class for ghrdnl package."""

    options: Options = {"debug": False, "noop": False, "quiet": False, "verbose": False}

    _config: Configuration

    def __init__(
        self,
        cfg_fn: Optional[str],
        debug: bool,
        log_fn: Optional[str],
        noop: bool,
        quiet: bool,
        verbose: bool,
    ) -> None:
        """Constructor method for Config class."""
        Config.options["debug"] = debug
        Config.options["noop"] = noop
        Config.options["quiet"] = quiet
        Config.options["verbose"] = verbose
        self._config = {"products": []}
        if cfg_fn is None:
            self._load_config(DEFAULT_CONFIG_FILE)
        else:
            self._load_config(cfg_fn)
        if log_fn is None:
            if "log_file_path" in self._config:
                log_fn = self._config["log_file_path"]
        self._init_logging(log_fn)
        self._ensure_requirements()

    @classmethod
    def _init_logging(cls, log_fn: Optional[PathSpec] = None) -> None:
        """Initialize logging."""
        level = cls._log_level()
        quiet = cls.options["quiet"]
        if quiet or level != "DEBUG":
            # Remove the default logger
            logger.remove()
            if not quiet:
                logger.add(sys.stdout, level=level)
        if log_fn is not None:
            logger.add(log_fn, level=level)
        logger.debug(f"Logging initialized at level {level}")

    def products(self) -> list[Product]:
        """Return the products."""
        return self._config["products"]

    def _ensure_requirements(self) -> None:
        """Ensure required dependencies are available."""
        gh: str | None
        if "gh_path" in self._config:
            gh = self._config.get("gh_path", "")
        else:
            gh = shutil.which("gh")
            if gh is not None:
                self._config["gh_path"] = gh
            else:
                raise ValueError("Failed to find 'gh' command in PATH")
        raise_file_not_executable_if(gh)

    @classmethod
    def _log_level(cls) -> str:
        if cls.options["debug"]:
            return "DEBUG"
        elif cls.options["verbose"]:
            return "INFO"
        return "WARNING"

    def _load_config(self, cfg_fn: PathSpec) -> None:
        """Load configuration."""
        cfg_path = Path(cfg_fn)
        if cfg_path.exists():
            with open(cfg_path, "r") as fn:
                self._config = yaml.safe_load(fn)
        else:
            logger.warning(f"Configuration file {cfg_path} not found")
