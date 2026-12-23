"""Build the three-page R199 reader's guide. See README.md for fonts and versions."""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
OUT = Path(__file__).with_suffix(".pdf")
BASE = "https://github.com/clickbytes/EUREKA/blob/v0.3.0/"
W, H = A4
L, R = 47, W - 47
INK, TEAL, RUST = "#132D3B", "#006960", "#A44519"
GREY, LINE, MINT, PAPER = "#42616A", "#CFDCD9", "#E6F3EE", "#FFFEFA"


def label(c, x, y, txt, size=10, font="Sans", color=INK, align="left"):
    """Page coordinates are measured from the top left."""
    glyphs = pdfmetrics.getFont(font).face.charToGlyph
    assert all(glyphs.get(ord(ch)) for ch in txt), (font, txt)
    width = pdfmetrics.stringWidth(txt, font, size)
    left = x - {"left": 0, "center": width / 2, "right": width}[align]
    assert L - 1 <= left and left + width <= R + 1, txt
    c.setFillColor(HexColor(color))
    c.setFont(font, size)
    c.drawString(left, H - y, txt)


def stroke(c, x, y, right, bottom, color=LINE, thick=0.7):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(thick)
    c.line(x, H - y, right, H - bottom)


def panel(c, top, height):
    c.setFillColor(HexColor(MINT))
    c.rect(L, H - top - height, R - L, height, fill=1, stroke=0)


def para(c, y, text, size=11, leading=17, color=INK, x=L, limit=R):
    line = ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if pdfmetrics.stringWidth(trial, "Sans", size) > limit - x:
            label(c, x, y, line, size, color=color)
            line = ""
            y += leading
        line = f"{line} {word}".strip()
    label(c, x, y, line, size, color=color)
    return y


def page(c, number, topic, title):
    c.setFillColor(HexColor(PAPER))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    label(c, L, 43, "EUREKA    /    STO FORMULA ATLAS", 9, "Bold", TEAL)
    label(c, R, 43, f"30    /    {topic.upper()}", 9, "Bold", GREY, "right")
    stroke(c, L, 56, R, 56, TEAL, 1)
    label(c, L, 105, title, 26, "Serif")
    stroke(c, L, 789, R, 789)
    label(c, L, 809, "v0.3.0     /     23 DEC 2026     /     R199     /     E-156", 8.5, "Bold", GREY)
    label(c, R, 809, f"0{number}    /    03", 9, "Bold", TEAL, "right")
    c.bookmarkPage(str(number))
    c.addOutlineEntry(title, str(number))


def heading(c, y, text):
    label(c, L, y, text, 16, "Serif", TEAL)


def first(c):
    page(c, 1, "The question", "Can one calibration fit every window?")
    end = para(c, 143, "Each pair of observation windows can agree exactly while all three disagree. "
               "Try fitting the same two positive coefficients to these counts in cycles.", 12, 19)
    assert end < 193
    panel(c, 199, 31)
    for i, row in enumerate([
        ("Clock response", "Window 1", "Window 2", "Window 3"),
        ("A    /    Λ", "1", "1", "1"),
        ("B    /    v", "1", "2", "3"),
        ("C    /    Λ + v", "2", "3", "7/2"),
    ]):
        for j, text in enumerate(row):
            label(c, [L+12, 269, 382, 491][j], 219 + i*31, text, 10 if not i else 12,
                  "Bold" if not i else "Sans", TEAL if not i else INK, "center" if j else "left")
        stroke(c, L, 230 + i*31, R, 230 + i*31)
    label(c, W/2, 365, "C = αA + βB       with       α > 0,   β > 0", 17, "Serif", TEAL, "center")
    end = para(c, 403, "The first two columns force α = β = 1. This predicts 4 in the third, "
               "where the table gives 7/2. Columns 1 and 3 instead give (5/4, 3/4). "
               "Columns 2 and 3 give (2, 1/2). Each choice fails on the column it leaves out.")
    assert end < 470
    heading(c, 494, "Where the equation comes from")
    end = para(c, 523, "Suppose three clocks count the same events in a local proper-time window. "
               "Their rates are proportional to two positive energies Λ and v and to their sum. "
               "Clocks A, B and C have stable factors ρ₁, ρ₂ and ρ₃ in Hz/J. One positive gain g applies to the whole window.")
    assert end < 590
    label(c, L, 616, "A = gρ₁ ∫ Λ dτ       B = gρ₂ ∫ v dτ       C = gρ₃ ∫ (Λ + v) dτ", 14, "Serif")
    end = para(c, 648, "Divide the first two counts by their factors and substitute in the third. "
               "The gain cancels. The ratios α = ρ₃/ρ₁ and β = ρ₃/ρ₂ must work in every window.")
    assert end < 704
    stroke(c, L, 718, R, 718)
    para(c, 743, "Scope   /   These are constructed counts under assumed response laws. "
         "They illustrate a mathematical constraint and provide no experimental test of STO.", 10, 15, GREY)
    c.showPage()


def curve(c, x, triple):
    """Illustrative rendering only. Both threshold proofs are algebraic."""
    left, top, width, height = x + 26, 374, 197, 122
    def pos(t, g):
        return left + t * width, top + height * (2.5 - g) / 1.5

    def ratio(t):
        values = [1/2, (1+t)/3, (2+4*t)/7] if triple else [1/2, (1+t)/5]
        return max(values) / min(values)

    for g in (1, 1.5, 2, 2.5):
        _, y = pos(0, g)
        stroke(c, left, y, left+width, y)
        label(c, left-6, y+3, str(g), 8, "Sans", GREY, "right")
    for t, txt in [(0, "0"), (.5, "½"), (1, "1")]:
        xx, y = pos(t, 1)
        label(c, xx, y+15, txt, 9, "Sans", GREY, "center")
    best = 3/8 if triple else 1
    _, by = pos(best, ratio(best))
    c.setDash(4, 3)
    stroke(c, left, by, left+width, by, RUST, 1.3)
    c.setDash()
    points = sorted({i/400 for i in range(401)} | {1/5, 3/8, 1/2})
    path = c.beginPath()
    for i, t in enumerate(points):
        xx, yy = pos(t, ratio(t))
        (path.lineTo if i else path.moveTo)(xx, H - yy)
    c.setStrokeColor(HexColor(TEAL))
    c.setLineWidth(2)
    c.drawPath(path)
    for t in (0, 1, best):
        xx, yy = pos(t, ratio(t))
        c.setFillColor(HexColor(INK if 0 < t < 1 else PAPER))
        c.circle(xx, H - yy, 3.2, fill=1)
    label(c, left + width/2, 532, "Coefficient fraction t", 9, "Sans", GREY, "center")


def second(c):
    page(c, 2, "Error limits", "When does equality count?")
    end = para(c, 143, "Give each count its own error factor between exp(−ε) and exp(ε). "
               "The half-width ε is measured on a natural log scale. Use the displayed counts "
               "A, B and C to define a line for each window j.")
    assert end < 192
    panel(c, 207, 72)
    label(c, W/2, 234, "t = β/(α + β)            dⱼ(t) = [(1 − t)Aⱼ + tBⱼ] / Cⱼ", 14, "Serif", TEAL, "center")
    label(c, W/2, 261, "G(t) = max dⱼ(t) / min dⱼ(t)      ≤      K = exp(4ε)", 14, "Serif", TEAL, "center")
    para(c, 305, "A fit exists if the solid curve G reaches or falls below the dashed budget K for "
         "some 0 < t < 1. Both graphs show the lowest budget on the closed interval.", 10.5, 16)
    for x, triple in [(L, False), (L+262, True)]:
        label(c, x, 354, "Three windows   /   K = 12/11" if triple else "Two windows   /   K = 5/4", 10, "Bold", TEAL)
        curve(c, x, triple)
    label(c, L, 568, "ε > ¼ ln(5/4)", 17, "Serif", RUST)
    label(c, L+262, 568, "ε ≥ ¼ ln(12/11)", 17, "Serif", TEAL)
    end = para(c, 596, "Take A = (1, 1), B = (1, 2) and C = (2, 5). "
               "Then G(t) = 5/[2(1 + t)]. Its lowest value occurs only at t = 1, "
               "which forces α = 0. Every larger budget permits positive weights.", 10.5, 16, x=L, limit=L+233)
    assert end < 700
    end = para(c, 596, "Use the table on page 1. At t = 3/8 the three lines give "
               "1/2, 11/24 and 1/2. The only minimizing fraction is inside the allowed interval. "
               "Both weights are positive at equality.", 10.5, 16, x=L+262)
    assert end < 700
    stroke(c, L, 716, R, 716)
    para(c, 741, "In the atlas   /   Search for R199/F04. Choose At limit, switch between the two "
         "tables, then raise the budget one step. Open circles mark excluded coefficients.", 10, 15, GREY)
    c.showPage()


def third(c):
    page(c, 3, "The decision", "A test for the whole table")
    heading(c, 148, "1   Recover the true readings")
    end = para(c, 176, "Assume independently realizable windows and a product of closed positive "
               "count intervals. For given weights, the possible sums fill the interval from "
               "αA⁻ + βB⁻ to αA⁺ + βB⁺. It must intersect [C⁻, C⁺]. Interpolating both pure "
               "counts by the same fraction reaches any sum between the extremes.")
    assert end < 248
    heading(c, 269, "2   Require the same weights throughout")
    end = para(c, 298, "For the common log half-width on page 2 put q = exp(2ε) and s = α + β. "
               "Each side of the mixture can move by a factor exp(ε). Their relative freedom gives "
               "1/q ≤ s dⱼ(t) ≤ q for each j. The scale intervals intersect when there is a common s.")
    assert end < 357
    label(c, W/2, 384, "∃ s  ∈  [1 / (q min dⱼ),  q / max dⱼ]    ⇔    G(t) ≤ q²", 14, "Serif", TEAL, "center")
    end = para(c, 414, "For a fixed budget compare each line dⱼ to every line multiplied by q². "
               "Each comparison gives a linear inequality in t. Intersect them all with (0, 1). "
               "A single interior point is enough.")
    assert end < 465
    heading(c, 494, "3   Find a witness to failure")
    end = para(c, 522, "Each window defines a convex set of positive weight pairs. For a finite "
               "collection with empty intersection, at most three windows suffice to prove failure. "
               "The table on page 1 shows that two may be insufficient. P101 gives the proof "
               "and compares known weights with gains that can drift.")
    assert end < 591
    for x, name, url in [(L, "Working paper P101", "papers/P101/paper.pdf"),
                         (L+170, "Proof and controls", "experiments/R199/RUN-001.md"),
                         (L+337, "Source assumptions", "experiments/R199/sources.md")]:
        label(c, x, 618, name, 9.5, "Bold", TEAL)
        c.linkURL(BASE+url, (x, H-623, x+132, H-605), relative=0)
    panel(c, 646, 121)
    label(c, L+14, 671, "An obstruction when windows share events", 13, "Serif", TEAL)
    end = para(c, 696, "Let A = (1, 1, 1), B = (1, 2, 3) and C = (2, 3, 4). Although C = A + B, "
               "the third column cannot be the union of the first two disjoint windows. "
               "Adding the underlying actions forces its B/A ratio to be a positive weighted "
               "average of 1 and 2. The reported ratio is 3.", 10.3, 15, x=L+14, limit=R-14)
    assert end < 761
    c.showPage()


def main():
    for name, file in [("Sans", "DejaVuSans"), ("Bold", "DejaVuSans-Bold"), ("Serif", "DejaVuSerif")]:
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / (file + ".ttf"))))
    c = Canvas(str(OUT), pagesize=A4, invariant=1)
    c.setTitle("Can one calibration fit every window? | STO atlas 0.3.0")
    c.setAuthor("EUREKA")
    first(c)
    second(c)
    third(c)
    c.save()


if __name__ == "__main__":
    main()
