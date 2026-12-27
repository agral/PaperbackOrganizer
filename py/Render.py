#!/usr/bin/env python3

"""
Render is a module for rendering the common elements
(binder marks, splits, meshes, etc.) on all the specialized
pages in the organizer.
"""

import calendar
import datetime

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm

from Geometry import Rectangle, Page
from Filesystem import Filesystem


def float_range(start, stop, increment):  # so that we can use range() with floats
    while start < stop:
        yield start
        start += increment


def middleCutMark(canvas):
    """Draws the vertical line where the A4 page should be cut in two."""
    x = 0.5 * Page.W
    yStart, yEnd = 10 * mm, Page.H - (10 * mm)
    canvas.setStrokeColorRGB(0.67, 0.67, 0.67)
    canvas.setLineWidth(0.1 * mm)
    canvas.line(x, yStart, x, yEnd)


def punchholeMarks(canvas):
    """Draws four punchhole marks where the binder will hold the page in place."""
    CROSS_SIZE = 3 * mm
    S = 0.5 * CROSS_SIZE
    xHolesL = 10 * mm
    xHolesR = Page.W - (10 * mm)
    yHoles = [27.5 * mm, 72.5 * mm, 137.5 * mm, 182.5 * mm]
    canvas.setStrokeColorRGB(0.67, 0.67, 0.67)
    canvas.setLineWidth(0.2 * mm)
    for y in yHoles:
        canvas.line(xHolesL - S, y, xHolesL + S, y)
        canvas.line(xHolesL, y - S, xHolesL, y + S)
        canvas.line(xHolesR - S, y, xHolesR + S, y)
        canvas.line(xHolesR, y - S, xHolesR, y + S)


def squareGrid(canvas, r: Rectangle):
    """Draws the square grid for note taking. This takes the most space on the printed page."""
    GRID_SIZE = 5 * mm

    canvas.setStrokeColorRGB(0.75, 0.75, 0.75)
    canvas.setLineWidth(0.2 * mm)
    for x in float_range(r.x1 + GRID_SIZE, r.x2, GRID_SIZE):  # draw the vertical bars:
        canvas.line(x, r.y1, x, r.y2)
    for y in float_range(r.y1 + GRID_SIZE, r.y2, GRID_SIZE):  # draw horizontal bars:
        canvas.line(r.x1, y, r.x2, y)

    # Then draw the outline with slightly darker and wider line style:
    canvas.setLineJoin(2)  # "square-like" joints
    canvas.setLineWidth(0.5 * mm)
    canvas.setStrokeColorRGB(0.55, 0.55, 0.55)
    path = canvas.beginPath()
    path.moveTo(r.x1, r.y1)
    path.lineTo(r.x2, r.y1)
    path.lineTo(r.x2, r.y2)
    path.lineTo(r.x1, r.y2)
    path.lineTo(r.x1, r.y1)
    path.close()
    canvas.drawPath(path)

    # Draws the title and the date bars on the top:
    canvas.setStrokeColorRGB(0.1, 0.1, 0.1)
    canvas.setLineWidth(0.3 * mm)
    canvas.line(r.x1 + (10 * mm), r.y1 - (1 * mm), r.x2 - (10 * mm), r.y1 - (1 * mm))
    if r.x1 < 0.5 * Page.W:
        canvas.line(
            r.x2 + (3 * mm), r.y1 - (1 * mm), (0.5 * Page.W) - (3 * mm), r.y1 - (1 * mm)
        )
    else:
        canvas.line(
            (0.5 * Page.W) + (3 * mm), r.y1 - (1 * mm), r.x1 - (3 * mm), r.y1 - (1 * mm)
        )


def summarySpace(canvas, r: Rectangle):
    """Draws two lines serving as summary space.
    The lines are drawn at the top and the bottom of the provided Rectangle r."""
    canvas.setStrokeColorRGB(0, 0, 0)
    canvas.setLineWidth(0.1 * mm)
    canvas.setDash(1, 3)  # sets the dash style: one dot on, three dots off.
    canvas.line(r.x1, r.y1, r.x2, r.y1)
    canvas.line(r.x1, r.y2, r.x2, r.y2)
    canvas.setDash(1, 0)  # re-set the dash style back to "all dots on".


def bottomCorner(canvas, r: Rectangle, logo_r: Rectangle, fs: Filesystem):
    """Draws the extra fluff that goes into the bottom corner."""

    canvas.setStrokeColorRGB(0.8, 0.8, 0.8)
    canvas.setLineWidth(0.5 * mm)
    canvas.line(r.x1 + (3 * mm), r.y1, r.x2 - (3 * mm), r.y1)
    # A bit of a hack. If we're on the right side, want to draw the line
    # on the right edge of the bounding box.
    if r.x1 < 0.5 * Page.W:
        canvas.line(r.x1, r.y1 + (3 * mm), r.x1, r.y2)
    else:
        canvas.line(r.x2, r.y1 + (3 * mm), r.x2, r.y2)

    # Note: bottomup=0 causes all rendered images to be flipped on Y-axis.
    # To render images properly, apply -1 scale for the image only:
    canvas.saveState()
    canvas.scale(1, -1)
    w, h = logo_r.x2 - logo_r.x1, logo_r.y2 - logo_r.y1
    canvas.drawImage(
        fs.getImgGralinskiPath(),
        logo_r.x1,
        -logo_r.y1 - h,  # Note #2: y must be negative in this mode (scale applied).
        width=w,
        height=h,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto",
    )
    canvas.restoreState()

    canvas.setFillColorRGB(0.1, 0.1, 0.1)
    canvas.setFont("NotoSans", 10)
    caption = "gralin.ski"
    width = canvas.stringWidth(caption)

    x = r.x1 + 0.5 * (r.x2 - r.x1 - width)
    canvas.drawString(x, logo_r.y2 + (4 * mm), caption)


def calendarSpace(canvas, r: Rectangle):
    """Draws the calendar in the provided space."""
    today = datetime.datetime.today()
    year, month = today.year, today.month
    x, y = r.x1, r.y1
    canvas.setFont("NotoMono", 5)
    canvas.setFillColorRGB(0.55, 0.55, 0.55)
    for deltaM in range(10):
        text = calendar.month(year, month)
        lines = text.split("\n")
        for line in lines:
            if "Mo Tu We Th Fr Sa Su" in line:
                continue
            canvas.drawString(x, y, line)
            y += 6
        y += 6  # An extra newline separating months.
        month += 1
        if month > 12:
            month = 1
            year += 1


def debugInfo(canvas):
    nowstr = str(datetime.datetime.now())
    canvas.setFillColorRGB(0.1, 0.75, 0.1)
    canvas.setFont("NotoMono", 8)
    canvas.drawString(50 * mm, 7 * mm, nowstr)
