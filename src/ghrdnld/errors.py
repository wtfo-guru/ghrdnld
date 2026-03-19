"""Errors module for ghrdnl package."""

import errno
import os
from pathlib import Path
from typing import NoReturn

from ghrdnld.constants import PathSpec


def raise_file_not_executable(path: PathSpec) -> NoReturn:
    """Raises a PermissionError exception for the given path.

    Parameters
    ----------
    path : PathSpec
        The path is not executable.

    Raises
    ------
    PermissionError
        File is not executable
    """
    raise PermissionError(errno.EPERM, "File is not executable", str(path))


def raise_file_not_found(path: PathSpec) -> NoReturn:
    """Raises a FileNotFoundError exception for the given path.

    Parameters
    ----------
    path : PathSpec
        The path that was not found.

    Raises
    ------
    FileNotFoundError
        FileNotFoundError
    """
    raise FileNotFoundError(errno.ENOENT, os.strerror(errno.ENOENT), str(path))


def raise_file_not_found_if(path: PathSpec) -> None:
    """Call raise_file_not_found for the given path if it doesn't exist.

    Parameters
    ----------
    path : PathSpec
        Path of the file to test
    """
    fp = Path(path)
    if fp.exists():
        if fp.is_file():
            return
    raise_file_not_found(path)


def raise_file_not_executable_if(path: PathSpec) -> None:
    """Raised file not found or not executable for the given path.

    Parameters
    ----------
    path : PathSpec
        Path of the file to test
    """
    fp = Path(path)
    if fp.exists():
        if fp.is_file():
            if os.access(fp, os.X_OK):
                return
            else:
                raise_file_not_executable(fp)
    raise_file_not_found(fp)
