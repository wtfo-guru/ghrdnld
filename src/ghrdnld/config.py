"""Config module for ghrdnl package."""

import shutil
import sys
from pathlib import Path
from typing import NotRequired, Optional, TypedDict

import yaml
from loguru import logger

from ghrdnld.constants import HOME_DIR, PathSpec
from ghrdnld.errors import raise_file_not_executable_if

DEFAULT_CONFIG_FILE = HOME_DIR / ".config" / "ghrdnld" / "config.yaml"


class Product(TypedDict):
    org: str
    repo: str
    name: NotRequired[str]
    deb_pattern: NotRequired[str]
    rpm_pattern: NotRequired[str]
    codenames: NotRequired[list[str]]


class Configuration(TypedDict):
    products: list[Product]
    gh_path: NotRequired[str]
    cache_dir_path: NotRequired[str]
    log_file_path: NotRequired[str]


class Options(TypedDict):
    debug: bool
    download_only: bool
    noop: bool
    quiet: bool
    verbose: bool


class Config:  # noqa: WPS214
    """Config class for ghrdnl package."""

    options: Options = {
        "debug": False,
        "download_only": False,
        "noop": False,
        "quiet": False,
        "verbose": False,
    }

    _config: Configuration

    def __init__(  # noqa: WPS211
        self,
        cfg_fn: Optional[str],
        debug: bool,
        download_only: bool,
        log_fn: Optional[str],
        noop: bool,
        quiet: bool,
        verbose: bool,
    ) -> None:
        """Constructor method for Config class."""
        Config.options["debug"] = debug
        Config.options["download_only"] = download_only
        Config.options["noop"] = noop
        Config.options["quiet"] = quiet
        Config.options["verbose"] = verbose
        self._config = {"products": []}
        if cfg_fn is None:
            self._load_config(DEFAULT_CONFIG_FILE)
        else:
            self._load_config(cfg_fn)
        if log_fn is None:
            log_fn = self._config.get("log_file_path")
        self._init_logging(log_fn)
        self._ensure_requirements()

    def cache_dir_path(self, default: Path) -> Path:
        """Get the cache directory path."""
        cd = self._config.get("cache_dir_path")
        if cd is not None:
            if cd == "":
                self._config["cache_dir_path"] = str(default)
                logger.warning("Using default cache directory: {0}".format(default))
                return default
            else:
                return Path(cd)
        return default

    def gh_path(self) -> str:
        """Get the gh path."""
        gph = self._config.get("gh_path")
        if gph is None:
            raise KeyError("gh_path not found in config")
        return gph

    def products(self) -> list[Product]:
        """Return the products."""
        return self._config["products"]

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

    def _ensure_requirements(self) -> None:
        """Ensure required dependencies are available."""
        gh: str = self._config.get("gh_path", "")
        if gh == "":
            wr = shutil.which("gh")
            if wr is None:
                raise ValueError("Failed to find 'gh' command in PATH")
            gh = wr
            logger.info(f"Setting gh_path: {gh}")
            self._config["gh_path"] = gh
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
            self._validate_products()
        else:
            logger.warning(f"Configuration file {cfg_path} not found")

    def _validate_products(self) -> None:
        for product in self._config["products"]:
            if "org" not in product:
                raise KeyError(f"Missing 'org' in product: {product}")
            if "repo" not in product:
                raise KeyError(f"Missing 'repo' in product: {product}")
