#!/usr/bin/env python3

import os


class Filesystem:
    """Manages the interaction with the file system."""

    def __init__(self):
        dir_source = os.path.dirname(os.path.realpath(__file__))
        self.dir_root = os.path.abspath(os.path.join(dir_source, os.pardir))

        self.dir_out = os.path.abspath(os.path.join(self.dir_root, "out"))
        if not os.path.isdir(self.dir_out):
            os.mkdir(self.dir_out)

    def getRootPath(self):
        """Returns the absolute path to the project's root directory."""
        return self.dir_root

    def getOutPath(self) -> str:
        """Returns the absolute path to the project's output directory
        (where the generated PDF files are stored)."""
        return self.dir_out

    def getPdfNotepadPath(self) -> str:
        return os.path.join(self.dir_out, "Notepad.pdf")

    def getAssetsPath(self):
        """Returns the absolute path to the assets directory."""
        return "NOT IMPLEMENTED"
