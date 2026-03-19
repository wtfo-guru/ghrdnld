"""Product module for ghrdnl package."""

from pathlib import Path
from subprocess import CompletedProcess, run
from typing import NotRequired, TypedDict

from git import InvalidGitRepositoryError, Repo
from loguru import logger

from ghrdnld.config import Config
from ghrdnld.constants import HOME_DIR

DEFAULT_CACHE_DIR = HOME_DIR / ".cache"
# DEFAULT_REPOS_DIR = DEFAULT_CACHE_DIR / "repos"
# LATEST_DEBS = DEFAULT_CACHE_DIR / "latest" / "debs"
# LATEST_RPMS = DEFAULT_CACHE_DIR / "latest" / "rpms"


class Product(TypedDict):
    org: str
    repo: str
    name: NotRequired[str]
    deb_pattern: NotRequired[str]
    rpm_pattern: NotRequired[str]
    codenames: NotRequired[list[str]]


class ProductHandler:
    _product: Product
    _config: Config

    def __init__(self, product: Product, config: Config):
        self._product = product
        self._config = config
        if "cache_dir_path" in self._config:
            if self._config["cache_dir_path"] == "":
                self._cache_dir = DEFAULT_CACHE_DIR
                logger.warning(
                    "Using default cache directory: {0}".format(DEFAULT_CACHE_DIR)
                )
            else:
                self._cache_dir = Path(self._config["cache_dir_path"])
        else:
            self._cache_dir = DEFAULT_CACHE_DIR

    def process(self) -> int:
        """
        Process the product.

        Returns:
            int: Number of new assets processed
        """
        logger.info(f"Processing product: {self._product}")
        if not self._ensure_clone():
            return 0
        if self._download_new_assets():
            return 0
        return self._process_new_assets()

    def _ensure_clone(self, cfg: Config) -> bool:
        """Ensure the product repository is cloned locally."""
        logger.debug("Ensuring product clone.")
        org_dir = self._cache_dir / self._product["org"]
        repo_dir = org_dir / self._product["repo"]
        try:
            Repo(repo_dir)
        except InvalidGitRepositoryError:
            if repo_dir.exists():
                logger.warning(
                    "Skipping product clone - path already exists but is not a git repository!!: {0}".format(
                        repo_dir
                    )
                )
                return False
            repo_dir.parent.mkdir(parents=True, exist_ok=True, mode=0o755)

        repo_dir.parent.mkdir(parents=True, exist_ok=True, mode=0o755)
        self.run(
            (
                cfg["gh_path"],
                "repo",
                "clone",
                self._product["org"],
                self._product["repo"],
                repo_dir,
            )
        )
        if not repo_dir.exists():
            logger.error("Failed to clone repository: {0}".format(repo_dir))
            return False
        return True

    def _run(self, cmd: tuple[str, ...]) -> CompletedProcess:
        """Run a command."""
        logger.debug("Running command: {0}".format(" ".join(cmd)))
        return subprocess.run(cmd, check=False, capture_output=True, text=True)

    def _download_new_assets(self) -> int:
        """Ensure the latest product assets are downloaded."""
        logger.debug("Downloading new assets.")
        return 0

    def _process_new_assets(self) -> int:
        """Process new product assets."""
        logger.debug("Processing new assets.")
        return 0
