#!/usr/bin/env python3

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape

def main():
    c = canvas.Canvas("Notepad.pdf", pagesize=landscape(A4), bottomup=0)
    c.drawString(100, 100, "Hello, World!")
    c.showPage()
    c.save()

if __name__ == "__main__":
    main()
