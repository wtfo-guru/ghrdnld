"""Product module for ghrdnl package."""

from __future__ import annotations

from pathlib import Path
from subprocess import CompletedProcess, run

from git import InvalidGitRepositoryError, Repo
from loguru import logger

from ghrdnld.config import Config, Product
from ghrdnld.constants import DEFAULT_DIR_MODE, HOME_DIR

DEFAULT_CACHE_DIR = HOME_DIR / ".cache"


# DEFAULT_REPOS_DIR = DEFAULT_CACHE_DIR / "repos"
# LATEST_DEBS = DEFAULT_CACHE_DIR / "latest" / "debs"
# LATEST_RPMS = DEFAULT_CACHE_DIR / "latest" / "rpms"
def make_msg(*args: str) -> str:
    return " ".join(args)


class ProductHandler:
    _product: Product
    _config: Config
    _cache_dir: Path
    _repos_dir: Path

    def __init__(self, product: Product, config: Config):
        self._product = product
        self._config = config
        self._cache_dir = config.cache_dir_path(DEFAULT_CACHE_DIR)
        self._repos_dir = self._cache_dir / "repos"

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

    def _check_repository(self, repo_dir: Path) -> bool:
        """Check if the repository is valid."""
        if repo_dir.exists():
            if repo_dir.is_dir():
                Repo(repo_dir)
                return True
            raise NotADirectoryError(f"Path exists but is not a directory: {repo_dir}")
        raise FileNotFoundError(f"Directory not found: {repo_dir}")

    def _ensure_clone(self) -> tuple[bool, Path]:
        """Ensure the product repository is cloned locally."""
        logger.debug("Ensuring product clone.")
        org_dir = self._repos_dir / self._product["org"]
        repo_dir = org_dir / self._product["repo"]
        try:
            repo_ok = self._check_repository(repo_dir)
        except FileNotFoundError:
            repo_ok = False
        except NotADirectoryError:
            logger.warning(
                "{0}!!: {1}".format(
                    make_msg(
                        "Skipping product clone - path",
                        "exists but is not a directry",
                    ),
                    repo_dir,
                )
            )
            return False, repo_dir
        except InvalidGitRepositoryError:
            logger.warning(
                "{0}!!: {1}".format(
                    make_msg(
                        "Skipping product clone - path already",
                        "exists but is not a git repository",
                    ),
                    repo_dir,
                )
            )
            return False, repo_dir
        if not repo_ok:
            return repo_ok, repo_dir
        return self._clone_repository(repo_dir)


    def _clone_repository(self, repo_dir: Path) -> tuple[bool, Path]:
        repo_dir.parent.mkdir(parents=True, exist_ok=True, mode=DEFAULT_DIR_MODE)
        self._run_command(
            (
                self._config.gh_path(),
                "repo",
                "clone",
                "{0}/{1}".format(self._product["org"], self._product["repo"]),
                str(repo_dir),
            )
        )
        if self.

    def _run_command(self, argv: tuple[str, ...]) -> CompletedProcess[str]:
        """Run a command."""
        if Config.options["noop"]:
            output = "NOOP: {0}".format(" ".join(argv))
            return run(("echo", output), check=False, capture_output=False, text=True)
        logger.debug("Running command: {0}".format(" ".join(argv)))
        return run(argv, check=False, capture_output=True, text=True)

    def _download_new_assets(self) -> int:
        """Ensure the latest product assets are downloaded."""
        logger.debug("Downloading new assets.")
        return 0

    def _process_new_assets(self) -> int:
        """Process new product assets."""
        logger.debug("Processing new assets.")
        return 0
