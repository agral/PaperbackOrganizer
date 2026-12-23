#!/usr/bin/env python3

"""
Contains geometrical primitives.
"""


class Rectangle:
    """Holds a rectangle of given start and end coordinates."""

    def __init__(self, xStart, yStart, xEnd, yEnd):
        self.x1 = xStart
        self.y1 = yStart
        self.x2 = xEnd
        self.y2 = yEnd
