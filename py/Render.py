#!/usr/bin/env python3

"""
Render is a module for rendering the common elements
(binder marks, splits, meshes, etc.) on all the specialized
pages in the organizer.
"""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm


def middleCutMark(canvas, pagesize, overrides):
    """Draws the vertical line where the A4 page should be cut in two."""
    x = 0.5 * pagesize[0]
    yStart, yEnd = 10 * mm, pagesize[1] - (10 * mm)
    canvas.setStrokeColorRGB(0.67, 0.67, 0.67)
    canvas.setLineWidth(0.1 * mm)
    canvas.line(x, yStart, x, yEnd)
