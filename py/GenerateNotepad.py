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

    Render.middleCutMark(c)
    Render.punchholeMarks(c)
    Render.squareGrid(c, Page.SQUARE_GRID_L)
    Render.squareGrid(c, Page.SQUARE_GRID_R)

    Render.summarySpace(c, Page.SUMMARY_SPACE_L)
    Render.summarySpace(c, Page.SUMMARY_SPACE_R)

    Render.calendarSpace(c, Page.CALENDAR_L)
    Render.calendarSpace(c, Page.CALENDAR_R)

    Render.bottomCorner(c, Page.CORNER_L, Page.LOGO_L, fs)
    Render.bottomCorner(c, Page.CORNER_R, Page.LOGO_R, fs)
    # Render.debugInfo(c)
    c.showPage()

    # The next page has everything but cut marks rendered again:
    Render.squareGrid(c, Page.SQUARE_GRID_L)
    Render.squareGrid(c, Page.SQUARE_GRID_R)

    Render.summarySpace(c, Page.SUMMARY_SPACE_L)
    Render.summarySpace(c, Page.SUMMARY_SPACE_R)

    Render.calendarSpace(c, Page.CALENDAR_L)
    Render.calendarSpace(c, Page.CALENDAR_R)

    Render.bottomCorner(c, Page.CORNER_L, Page.LOGO_L, fs)
    Render.bottomCorner(c, Page.CORNER_R, Page.LOGO_R, fs)
    c.showPage()
    c.save()


if __name__ == "__main__":
    main()
