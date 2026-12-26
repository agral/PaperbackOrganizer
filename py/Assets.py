#!/usr/bin/env python3

import os


class Assets:
    """Manages external assets: fonts, images, etc."""

    def __init__(self):
        pass

    @classmethod
    def getAssetsPath(cls):
        """Returns the absolute path to the assets directory."""
        dir_source = os.path.dirname(os.path.realpath(__file__))
        return dir_source
