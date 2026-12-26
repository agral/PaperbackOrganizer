#!/usr/bin/env python3

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from Geometry import Rectangle, Page
import Render
from Filesystem import Filesystem


def main():
    fs = Filesystem()
    fs.registerCustomFonts()
    c = canvas.Canvas(fs.getPdfNotepadPath(), Page.SIZE, bottomup=0)
    c.drawString(100, 100, "Hello, World!")

    Render.middleCutMark(c)
    Render.punchholeMarks(c)
    Render.squareGrid(c, Page.SQUARE_GRID_L)
    Render.squareGrid(c, Page.SQUARE_GRID_R)

    Render.summarySpace(c, Page.SUMMARY_SPACE_L)
    Render.summarySpace(c, Page.SUMMARY_SPACE_R)

    """
    Render.calendarSpace(
        c, Rectangle(126 * mm, 10 * mm, PAGE_SIZE[0] / 2 - (1 * mm), 185 * mm)
    )
    """

    Render.bottomCorner(c, Page.CORNER_L)
    Render.bottomCorner(c, Page.CORNER_R)
    Render.debugInfo(c)

    c.showPage()
    c.save()


if __name__ == "__main__":
    main()
