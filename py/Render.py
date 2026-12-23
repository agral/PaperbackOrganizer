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


def punchholeMarks(canvas, pagesize):
    """Draws four punchhole marks where the binder will hold the page in place."""
    CROSS_SIZE = 3 * mm
    S = 0.5 * CROSS_SIZE
    xHolesL = 10 * mm
    xHolesR = pagesize[0] - (10 * mm)
    yHoles = [27.5 * mm, 72.5 * mm, 137.5 * mm, 182.5 * mm]
    canvas.setStrokeColorRGB(0.67, 0.67, 0.67)
    canvas.setLineWidth(0.2 * mm)
    for y in yHoles:
        canvas.line(xHolesL - S, y, xHolesL + S, y)
        canvas.line(xHolesL, y - S, xHolesL, y + S)
        canvas.line(xHolesR - S, y, xHolesR + S, y)
        canvas.line(xHolesR, y - S, xHolesR, y + S)
