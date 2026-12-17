# -*- coding: utf-8 -*-
"""Scans a folder for line endings"""

from importlib import metadata

__author__ = """Tom Nijhof-Verhees"""
try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    __version__ = "0.0.0"
