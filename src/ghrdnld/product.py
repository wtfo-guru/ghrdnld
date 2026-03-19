"""Product module for ghrdnl package."""

from typing import NotRequired, TypedDict

from loguru import logger


class Product(TypedDict):
    org: str
    repo: str
    name: NotRequired[str]
    deb_pattern: NotRequired[str]
    rpm_pattern: NotRequired[str]
    codenames: NotRequired[list[str]]


class ProductHandler:
    _product: Product

    def __init__(self, product: Product):
        self._product = product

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

    def _ensure_clone(self) -> bool:
        """Ensure the product repository is cloned locally."""
        logger.debug("Ensuring product clone.")
        return True

    def _download_new_assets(self) -> int:
        """Ensure the latest product assets are downloaded."""
        logger.debug("Downloading new assets.")
        return 0

    def _process_new_assets(self) -> int:
        """Process new product assets."""
        logger.debug("Processing new assets.")
        return 0
