#!/usr/bin/env python3

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from Geometry import Rectangle, Page
import Render


def main():
    PAGE_SIZE = Page.SIZE
    c = canvas.Canvas("Notepad.pdf", PAGE_SIZE, bottomup=0)
    c.drawString(100, 100, "Hello, World!")

    Render.middleCutMark(c, PAGE_SIZE, None)
    Render.punchholeMarks(c, PAGE_SIZE)
    Render.squareGrid(c, Rectangle(15 * mm, 10 * mm, 125 * mm, 185 * mm))
    Render.squareGrid(
        c,
        Rectangle(
            PAGE_SIZE[0] - (125 * mm), 10 * mm, PAGE_SIZE[0] - (15 * mm), 185 * mm
        ),
    )

    Render.summarySpace(c, Rectangle(15 * mm, 193 * mm, 125 * mm, 201 * mm))
    Render.summarySpace(
        c,
        Rectangle(
            PAGE_SIZE[0] - (125 * mm), 193 * mm, PAGE_SIZE[0] - (15 * mm), 201 * mm
        ),
    )

    Render.calendarSpace(
        c, Rectangle(126 * mm, 10 * mm, PAGE_SIZE[0] / 2 - (1 * mm), 185 * mm)
    )

    c.showPage()
    c.save()


if __name__ == "__main__":
    main()
