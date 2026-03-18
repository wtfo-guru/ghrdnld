"""Latest module for ghrdnl package."""

import sys
from types import MappingProxyType
from typing import Optional

import click

from ghrdnld.config import Config
from ghrdnld.constants import VERSION

CONTEXT_SETTINGS = MappingProxyType({"help_option_names": ["-h", "--help"]})


@click.command(context_settings=CONTEXT_SETTINGS)
@click.option(
    "--config",
    "-c",
    required=False,
    help="Specify config file (default: ~/.config/ghrdnld/config.yaml)",
)
@click.option(
    "--debug/--no-debug", default=Config.options["debug"], help="Specify debug flag"
)
@click.option("--log", "-l", required=False, help="Specify log file (default: stdout)")
@click.option(
    "--noop/--no-noop", default=Config.options["noop"], help="Specify noop flag"
)
@click.option(
    "--verbose/--no-debug",
    default=Config.options["verbose"],
    help="Specify verbose flag",
)
@click.version_option(VERSION)
def main(
    config: Optional[str], debug: bool, log: Optional[str], noop: bool, verbose: bool
) -> int:
    """This is the main function."""
    config = Config(config, debug, log, noop, verbose)
    exit_code = 0
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
