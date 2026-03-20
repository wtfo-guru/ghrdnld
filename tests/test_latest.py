"""Tests-level module for ghrdnld package."""

# import os
# from pathlib import Path

from unittest import TestCase

# import requests_mock
import testfixtures
from click.testing import CliRunner

from ghrdnld import latest
from ghrdnld.constants import VERSION

# from pyfakefs.fake_filesystem_unittest import TestCase


PROCESS_HELP = """Usage: main [OPTIONS]

  Main function for latest command.

Options:
  -c, --config TEXT               Specify config file (default:
                                  ~/.config/ghrdnld/config.yaml)
  -d, --debug / --no-debug        Specify debug flag
  -D, --download-only / --no-download-only
                                  Specify download only flag
  -l, --log TEXT                  Specify log file (default: stdout)
  -n, --noop / --no-noop          Specify noop flag
  -q, --quiet / --no-quiet        Specify quiet flag
  -v, --verbose / --no-debug      Specify verbose flag
  --version                       Show the version and exit.
  -h, --help                      Show this message and exit.
"""


class TestLatest(TestCase):
    """TestLatest class for package ghrdnld."""

    def test_process_version(self) -> None:
        runner = CliRunner()
        test_result = runner.invoke(latest.main, ["--version"])
        assert not test_result.exception
        assert test_result.exit_code == 0
        match = "main, version {0}".format(VERSION)
        assert test_result.output.strip() == match

    def test_process_help(self) -> None:
        runner = CliRunner()
        test_result = runner.invoke(latest.main, ["-h"])  # verifies the short context
        assert not test_result.exception
        assert test_result.exit_code == 0
        testfixtures.compare(PROCESS_HELP, test_result.output)
