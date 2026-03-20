"""Latest module for ghrdnl package."""

import sys
from types import MappingProxyType
from typing import Optional

import click

from ghrdnld.config import Config
from ghrdnld.constants import VERSION
from ghrdnld.product import ProductHandler

# from loguru import logger


CONTEXT_SETTINGS = MappingProxyType({"help_option_names": ["-h", "--help"]})


def _process_products(config: Config) -> int:
    """Process the configured products."""
    for product in config.products():
        ph = ProductHandler(product, config)
        ph.process()
    return 0


@click.command(context_settings=CONTEXT_SETTINGS)
@click.option(
    "--config",
    "-c",
    required=False,
    help="Specify config file (default: ~/.config/ghrdnld/config.yaml)",
)
@click.option(
    "--debug/--no-debug",
    "-d",
    default=Config.options["debug"],
    help="Specify debug flag",
)
@click.option(
    "--download-only/--no-download-only",
    "-D",
    default=Config.options["download_only"],
    help="Specify download only flag",
)
@click.option("--log", "-l", required=False, help="Specify log file (default: stdout)")
@click.option(
    "--noop/--no-noop", "-n", default=Config.options["noop"], help="Specify noop flag"
)
@click.option(
    "--quiet/--no-quiet",
    "-q",
    default=Config.options["quiet"],
    help="Specify quiet flag",
)
@click.option(
    "--verbose/--no-debug",
    "-v",
    default=Config.options["verbose"],
    help="Specify verbose flag",
)
@click.version_option(VERSION)
def main(  # noqa: WPS211, WPS216
    config: Optional[str],
    debug: bool,
    download_only: bool,
    log: Optional[str],
    noop: bool,
    quiet: bool,
    verbose: bool,
) -> int:
    """Main function for latest command."""
    return _process_products(
        Config(config, debug, download_only, log, noop, quiet, verbose)
    )


if __name__ == "__main__":
    sys.exit(main())
