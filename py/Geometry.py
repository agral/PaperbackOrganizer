#!/usr/bin/env python3

"""
Contains geometrical coordinates that describe the page layout.
"""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm


class Rectangle:
    """Holds a rectangle of given start and end coordinates."""

    def __init__(self, xStart, yStart, xEnd, yEnd):
        self.x1 = xStart
        self.y1 = yStart
        self.x2 = xEnd
        self.y2 = yEnd


class Page:
    """Contains geometrical coordinates of a (generic) organizer's page"""

    SIZE = landscape(A4)
    W, H = SIZE[0], SIZE[1]
    SQUARE_GRID_L = Rectangle(15 * mm, 10 * mm, 125 * mm, 185 * mm)
    SQUARE_GRID_R = Rectangle(W - (125 * mm), 10 * mm, W - (15 * mm), 185 * mm)
    SUMMARY_SPACE_L = Rectangle(15 * mm, 193 * mm, 125 * mm, 201 * mm)
    SUMMARY_SPACE_R = Rectangle(W - (125 * mm), 193 * mm, W - (15 * mm), 201 * mm)
