"""Config module for ghrdnl package."""

import os
from pathlib import Path
from typing import Optional, TypedDict

import yaml

DEFAULT_CONFIG_FILE = Path.home() / ".config" / "ghrdnld" / "ghrdnld.yaml"


class Options(TypedDict):
    debug: bool
    noop: bool
    verbose: bool


class Config:
    """Config class for ghrdnl package."""

    options: Options = {"debug": False, "noop": False, "verbose": False}

    def __init__(
        self,
        cfg_fn: Optional[str],
        debug: bool,
        log_fn: Optional[str],
        noop: bool,
        verbose,
    ) -> None:
        """Constructor method for Config class."""
        Config.options["debug"] = debug
        Config.options["noop"] = noop
        Config.options["verbose"] = verbose
        if cfg_fn is None:
            self._load_config(DEFAULT_CONFIG_FILE)
        else:
            self._load_config(cfg_fn)
        self._init_logging(log_fn)

    def _init_logging(self, log_fn: Optional[str | Path | os.PathLike] = None) -> None:
        """Initialize logging."""
        pass

    def _load_config(self, cfg_fn: str | Path | os.PathLike) -> None:
        """Load configuration."""
        cfg_path = Path(cfg_fn)
        if cfg_path.exists():
            with open(cfg_path, "r") as fn:
                self._config = yaml.safe_load(fn)
        else:
            self._config = {}
