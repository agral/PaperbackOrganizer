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
    CALENDAR_L = Rectangle(126 * mm, 15 * mm, (W / 2) - (1 * mm), 185 * mm)
    CALENDAR_R = Rectangle((W / 2) + (1 * mm), 15 * mm, W - (126 * mm), 185 * mm)
    CORNER_L = Rectangle(125 * mm, 185 * mm, (W / 2) - (1 * mm), H - (7 * mm))
    CORNER_R = Rectangle((W / 2) + (1 * mm), 185 * mm, W - (125 * mm), H - (7 * mm))

    # Logo should be rendered in the middle of the bottom corner (X-wise).
    # It's a 10x10mm space.
    LOGO_SIZE = 8 * mm
    LOGO_TOP_MARGIN = 2 * mm
    CORNER_WIDTH_L = CORNER_L.x2 - CORNER_L.x1
    LOGO_L_X1 = CORNER_L.x1 + (0.5 * (CORNER_WIDTH_L - LOGO_SIZE))
    LOGO_L = Rectangle(
        LOGO_L_X1,
        CORNER_L.y1 + LOGO_TOP_MARGIN,
        LOGO_L_X1 + LOGO_SIZE,
        CORNER_L.y1 + LOGO_TOP_MARGIN + LOGO_SIZE,
    )
    CORNER_WIDTH_R = CORNER_R.x2 - CORNER_R.x1
    LOGO_R_X2 = CORNER_R.x2 - (0.5 * (CORNER_WIDTH_R - LOGO_SIZE))
    LOGO_R = Rectangle(
        LOGO_R_X2 - LOGO_SIZE,
        CORNER_R.y1 + LOGO_TOP_MARGIN,
        LOGO_R_X2,
        CORNER_R.y1 + LOGO_TOP_MARGIN + LOGO_SIZE,
    )
