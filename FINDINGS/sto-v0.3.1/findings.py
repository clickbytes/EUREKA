"""Build the findings review report from the committed review index."""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
OUT = Path(__file__).with_suffix(".pdf")
BASE = "https://github.com/clickbytes/EUREKA/blob/v0.3.1/"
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


from collections import Counter
import re

ROOT = Path(__file__).resolve().parents[2]


def page(c, number, topic, title):
    c.setFillColor(HexColor(PAPER))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    label(c, L, 43, 'EUREKA   /   FINDINGS REVIEW', 9, 'Bold', TEAL)
    label(c, R, 43, topic.upper(), 9, 'Bold', GREY, 'right')
    stroke(c, L, 56, R, 56, TEAL, 1)
    label(c, L, 104, title, 26, 'Serif')
    stroke(c, L, 789, R, 789)
    label(c, L, 809, 'v0.3.1   /   23 DEC 2026   /   ANALYTICAL AUDIT', 8.5, 'Bold', GREY)
    label(c, R, 809, f'0{number}   /   03', 9, 'Bold', TEAL, 'right')
    c.bookmarkPage(str(number))
    c.addOutlineEntry(title, str(number))


def heading(c, y, text):
    label(c, L, y, text, 16, 'Serif', TEAL)


def link(c, x, y, text, path):
    label(c, x, y, text, 10, 'Bold', TEAL)
    width = pdfmetrics.stringWidth(text, 'Bold', 10)
    c.linkURL(BASE+path, (x, H-y-4, x+width, H-y+13), relative=0)


def first(c):
    page(c, 1, 'Evidence coverage', 'What has been reviewed?')
    index = (ROOT / 'FINDINGS/REVIEW.md').read_text()
    states = Counter(re.findall(r'^\| E-\d{3} \| ([A-Z_]+) \|', index, re.M))
    total, reviewed = sum(states.values()), states['CONDITIONAL'] + states['PROVEN']
    panel(c, 130, 113)
    label(c, L+16, 177, str(total), 36, 'Serif', TEAL)
    label(c, L+182, 177, str(reviewed), 36, 'Serif', TEAL)
    label(c, L+347, 177, str(states['NEEDS_REVIEW']), 36, 'Serif', RUST)
    label(c, L+16, 211, 'Evidence records', 10, 'Bold')
    label(c, L+182, 211, 'Scoped reviews', 10, 'Bold')
    label(c, L+347, 211, 'Pending review', 10, 'Bold')
    end = para(c, 284, 'Each evidence ID leads to a result, its research plan and a check script. '
               'The review index links precise audited statements to their conditions, proofs and exact controls. '
               'A source record can contain further statements awaiting review.')
    assert end < 363
    heading(c, 382, 'A complete chain of mathematical evidence')
    for i, (name, detail) in enumerate([
        ('Inputs', 'Pinned source, units, observer and model assumptions'),
        ('Derivation', 'Explicit substitutions, identities, branches and domain'),
        ('Challenge', 'Counterexample, limiting cases and missing premise'),
        ('Review', 'Independent calculation, exact replay and corrected text'),
    ]):
        yy = 418 + i*50
        label(c, L+12, yy, name, 12, 'Bold', TEAL)
        label(c, L+122, yy, detail, 10, 'Sans')
        if i<3:stroke(c, L+12, yy+13, R, yy+13)
    heading(c, 641, 'Read the supporting records')
    link(c,L,672,'Findings review index','FINDINGS/REVIEW.md')
    link(c,L,703,'Baseline audit (156 original entries)','experiments/R201/audit/baseline-review.md')
    para(c,740,'The mathematical results depend on the stated models. Physical acceptance and experimental validation remain separate research questions.',10,15,GREY)
    c.showPage()


def second(c):
    page(c,2,'A new bound','Mass from a pressure record')
    end=para(c,145,'The original pressure inversion used separate pointwise caps on compactness, pressure ratio and pressure contribution. The audit gives an additional integral bound using a global pressure-to-energy-density ratio cap W in the same regular static isotropic model.')
    assert end<227
    panel(c,238,76)
    label(c,W/2,268,'mN / √(1 + 16W + 3W²)  ≤  m  ≤  mN',18,'Serif',TEAL,'center')
    label(c,W/2,295,'Finite W > 0, positive density, regular centre, no horizon',10,'Sans',GREY,'center')
    heading(c,353,'The pressure measure and its correction')
    para(c,383,'Let D = mN², χ = 2Gm/(rc²), w = P/ε and η = 4πr³P/(mc²). TOV gives d(m²) = (1−χ)dD/[(1+w)(1+η)]. Pressure decreases outward, hence η ≤ 3W.')
    heading(c,462,'Integrate before bounding compactness')
    end=para(c,493,'Put C = (1+W)(1+3W). Then D(R) ≤ C m(R)² + ∫χ dD. Monotonicity of m and integration by parts bound the last term by 12W m(R)², including the nonpositive outer boundary term. The regular centre removes the inner boundary term.')
    assert end<578
    heading(c,601,'Interpretation and verification')
    end=para(c,633,'The estimate permits a cut inside matter with nonzero edge pressure. It requires the no-horizon sign throughout. Sharpness remains open. The singular constant-ratio profile in P025 lies outside the regular-centre assumptions.',10.5,16)
    assert end<712
    link(c,L,733,'P023 revised working paper','papers/P023/paper.pdf')
    link(c,L,758,'R202/F01 proof and exact controls','experiments/R202/F01.md')
    c.showPage()


def third(c):
    page(c,3,'Boundary conditions','Three premises that matter')
    heading(c,147,'1   Absolute continuity of proper velocity')
    end=para(c,176,'For forward motion from rest to rest, absolute continuity of w = γv makes a proper-acceleration cap a global Lipschitz bound in laboratory time. A singular continuous ramp can have derivative zero almost everywhere and still violate the distance envelope.')
    assert end<253
    label(c,W/2,281,'w(t) ≤ min(at, a(T − t), C)',17,'Serif',TEAL,'center')
    link(c,L,314,'R203/F05 and P019 revision 2','experiments/R203/F05.md')
    heading(c,365,'2   Independent measurements of stress')
    end=para(c,394,'A symmetric integrated stress has six free entries. Six scalar boost directions recover them only when their dyads span the symmetric matrices. Momentum alone also requires the independent rest-energy anchor. Six coplanar directions supply rank three.')
    assert end<470
    link(c,L,489,'R201/F02 and P086 revision 2','experiments/R201/F02.md')
    heading(c,537,'3   The rest anchor in a two-speed test')
    end=para(c,566,'For a stationary preparation the paired normalized response is U. With r = √(1−β²), the candidate H + (B−Jβ²/2)/r fits both speed magnitudes even with nonzero J if the baseline H is free. The rest relation removes that counterexample.')
    assert end<637
    link(c,L,658,'R201/F04 exact obstruction','experiments/R201/F04.md')
    panel(c,686,80)
    label(c,W/2,713,'B = J(1 + r₁r₂)/2',14,'Serif',TEAL,'center')
    label(c,W/2,741,'H = U − J(r₁ + r₂)/2',14,'Serif',TEAL,'center')
    c.showPage()


def main():
    for name,file in [('Sans','DejaVuSans'),('Bold','DejaVuSans-Bold'),('Serif','DejaVuSerif')]:
        pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/(file+'.ttf'))))
    c=Canvas(str(OUT),pagesize=A4,invariant=1)
    c.setTitle('EUREKA findings review v0.3.1')
    c.setAuthor('EUREKA')
    first(c); second(c); third(c); c.save()

if __name__=='__main__':
    main()
