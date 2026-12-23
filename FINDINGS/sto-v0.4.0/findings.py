"""Build the three-page R200 findings report."""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
OUT = Path(__file__).with_suffix(".pdf")
BASE = "https://github.com/clickbytes/EUREKA/blob/v0.4.0/"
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


from math import hypot


def page(c, number, topic, title):
    c.setFillColor(HexColor(PAPER))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    label(c, L, 43, 'EUREKA   /   STO FORMULA ATLAS', 9, 'Bold', TEAL)
    label(c, R, 43, '31   /   '+topic.upper(), 9, 'Bold', GREY, 'right')
    stroke(c, L, 56, R, 56, TEAL, 1)
    label(c, L, 105, title, 26, 'Serif')
    stroke(c, L, 789, R, 789)
    label(c, L, 809, 'v0.4.0   /   23 DEC 2026   /   R200   /   E-167', 8.5, 'Bold', GREY)
    label(c, R, 809, f'0{number}   /   03', 9, 'Bold', TEAL, 'right')
    c.bookmarkPage(str(number)); c.addOutlineEntry(title, str(number))


def heading(c, y, text):
    label(c, L, y, text, 16, 'Serif', TEAL)


def link(c, x, y, text, path):
    label(c, x, y, text, 10, 'Bold', TEAL)
    c.linkURL(BASE+path, (x,H-y-4,x+pdfmetrics.stringWidth(text,'Bold',10),H-y+13),relative=0)


def first(c):
    page(c,1,'Shared exposure','Two windows and their union')
    end=para(c,145,'Three clocks respond to two positive energy scales and their sum. Each has a stable species factor and all three share a readout gain in each observation window. The third window covers precisely the first two disjoint windows.')
    assert end<217
    panel(c,233,85)
    # The upper row shows the partition; the lower row shows its union.
    for i,txt in enumerate(('First window','Second window')):
        x=L+14+i*(R-L-28)/2
        width=(R-L-34)/2
        c.setFillColor(HexColor('#CFE4DA'));c.rect(x,H-266,width,20,fill=1,stroke=0)
        label(c,x+width/2,259,txt,11,'Bold',TEAL,'center')
    c.setFillColor(HexColor('#B4D7CA'));c.rect(L+14,H-300,R-L-28,19,fill=1,stroke=0)
    label(c,W/2,293,'Exact union',11,'Bold',TEAL,'center')
    heading(c,360,'Actions add before the gains act')
    end=para(c,390,'Write Nⱼ = (Aⱼ, Bⱼ, Cⱼ) for the true counts in cycles. Positive dimensionless weights α, β describe the common relative species calibration. The gain ratios r₁ and r₂ convert the two constituent columns to the union gain.')
    assert end<460
    label(c,W/2,489,'Cⱼ = αAⱼ + βBⱼ      N₃ = r₁N₁ + r₂N₂',17,'Serif',TEAL,'center')
    heading(c,541,'The exact ratio test')
    end=para(c,571,'Set x = B/A and y = C/A. The three points must lie on y = α + βx. The union x is a positive weighted mean of the two constituent x values. It lies strictly between them, or all three points coincide. Stable common gains can be recovered from any accepted ratio triple.')
    assert end<651
    label(c,W/2,681,'x₃ = (1−λ)x₁ + λx₂      0 < λ < 1',15,'Serif',TEAL,'center')
    link(c,L,727,'P102 · Full derivation','papers/P102/paper.pdf')
    para(c,757,'Scope   /   Assumed responses, independently bounded count errors, exact shared events and positive constituent actions.',10,14,GREY)
    c.showPage()


def arrow(c,start,end,color):
    x,y=start;u,v=end;dx,dy=u-x,v-y;length=hypot(dx,dy);dx/=length;dy/=length
    a=(x+16*dx,y+16*dy);b=(u-16*dx,v-16*dy)
    stroke(c,*a,*b,color,1.8)
    p=c.beginPath();p.moveTo(b[0],H-b[1]);p.lineTo(b[0]-7*dx+3.5*dy,H-b[1]+7*dy+3.5*dx);p.lineTo(b[0]-7*dx-3.5*dy,H-b[1]+7*dy-3.5*dx);p.close()
    c.setFillColor(HexColor(color));c.drawPath(p,fill=1,stroke=0)


def second(c):
    page(c,2,'Threshold','A stronger joint obstruction')
    end=para(c,145,'Consider the three columns below. The third covers the union. An independent positive line and a possible pure-ratio order can both fit at q = 9/4. The joint fit nevertheless fails, where q = exp(2ε) for the common log half-width ε.')
    assert end<213
    panel(c,228,27)
    for i,row in enumerate([('Count','First','Second','Union'),('A','1','1','1'),('B','1','2','8'),('C','3','1','1')]):
        for j,value in enumerate(row):
            label(c,[L+12,267,380,491][j],246+27*i,value,11,'Bold' if not i else 'Sans',TEAL if not i else INK,'center' if j else 'left')
        stroke(c,L,255+27*i,R,255+27*i)
    heading(c,371,'One constraint cycle forces the result')
    para(c,399,'Let U = ln(C/A), V = ln(C/B). A shared positive line in the required ratio order makes U increase and V decrease. Bounds on the differences give arcs with weight ln d + k ln q. The cycle below uses three box arcs (teal) and three order arcs (gray).',10.5,16)
    nodes=[(83,477),(249,477),(499,477),(499,581),(249,581),(83,581)]
    names=['O','V₃','V₂','U₂','U₃','U₁']
    for i in range(6):arrow(c,nodes[i],nodes[(i+1)%6],TEAL if i in (0,2,5) else GREY)
    for (x,y),name in zip(nodes,names):
        c.setFillColor(HexColor(PAPER));c.setStrokeColor(HexColor(TEAL));c.circle(x,H-y,16,fill=1,stroke=1);label(c,x,y+4,name,11,'Bold',TEAL,'center')
    label(c,167,464,'q/8',12,'Bold',TEAL,'center');label(c,374,464,'1',10,'Sans',GREY,'center')
    label(c,515,532,'2q',12,'Bold',TEAL,'center');label(c,374,602,'1',10,'Sans',GREY,'center');label(c,167,602,'1',10,'Sans',GREY,'center');label(c,67,532,'q/3',12,'Bold',TEAL,'center')
    panel(c,632,74)
    label(c,W/2,656,'q³/12 ≥ 1  ⇒  q ≥ ∛12',17,'Serif',TEAL,'center')
    label(c,W/2,685,'ε > ln(12)/6     Contact is excluded.',14,'Bold',RUST,'center')
    link(c,L,749,'R200/F04 · Exact cycle test and proofs','experiments/R200/review.md')
    c.showPage()


def third(c):
    page(c,3,'Attainment','Which limits can be reached?')
    heading(c,147,'The four controls in chapter 31')
    para(c,174,'Each row supplies a distinct example. Compare the three pure ratios first, then the joint mixture and union constraints. The last column gives the exact common natural-log half-width.',10.5,16)
    panel(c,229,30)
    for i,row in enumerate([('Constituents','Union','Compatible ε'),('(1,1,2), (1,2,3)','(1,3,4)','> ln(3/2)/4'),('(1,1,2), (1,3,7/2)','(1,2,3)','≥ ln(12/11)/4'),('(1,1,2), (1,1,2)','(1,4,5)','≥ ln(4)/4'),('(1,1,3), (1,2,1)','(1,8,1)','> ln(12)/6')]):
        for j,value in enumerate(row):label(c,[L+10,L+236,L+350][j],249+i*32,value,10.5,'Bold' if i==0 else 'Sans',TEAL if i==0 else INK)
        stroke(c,L,259+i*32,R,259+i*32)
    heading(c,430,'The equal-gain comparison')
    end=para(c,461,'If all three readout gains are equal, the union counts must add directly. With unknown species weights, use a = αA, b = βB and c = C. Enforce the scaled count intervals and the linear sum equations on those same latent values.')
    assert end<530
    label(c,W/2,553,'cⱼ = aⱼ + bⱼ      a₃ = a₁ + a₂      b₃ = b₁ + b₂',14,'Serif',TEAL,'center')
    end=para(c,589,'For constituents (1,1,2) and (1,2,3), a reported union (8,12,20) fits at zero error with gains (1,1,4). Equal gains instead require ε ≥ ln 2. Equality is attained by doubling both constituents and halving the union.')
    assert end<654
    link(c,L,678,'R200 · Proof, exact checks and independent review','experiments/R200/RUN-001.md')
    panel(c,706,56)
    para(c,727,'A fit constructs a possible positive action history for the stipulated responses. Partially overlapping windows require an explicit intersection action.',10,15,x=L+12,limit=R-12)
    c.showPage()


def main():
    for name,file in [('Sans','DejaVuSans'),('Bold','DejaVuSans-Bold'),('Serif','DejaVuSerif')]:
        pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/(file+'.ttf'))))
    c=Canvas(str(OUT),pagesize=A4,invariant=1)
    c.setTitle('Two windows and their union | STO atlas 0.4.0');c.setAuthor('EUREKA')
    first(c); second(c); third(c); c.save()

if __name__=='__main__':main()
