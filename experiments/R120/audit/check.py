"""Independent session-four controls. No execution of registry text."""
from cmath import exp
from fractions import Fraction as F
from itertools import permutations
import json
from math import asin, isclose, pi, sin, sqrt
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]


def close(x, y):
    assert isclose(x, y, abs_tol=1e-10, rel_tol=0), (x, y)


def history(pulses, times):
    e, p = F(20 if len(pulses) == 3 else 10), F(0)
    action = x = F(0)
    proper = 0
    for i, t in enumerate(times):
        assert e > abs(p) and t >= 0
        x += t*p/e
        action += t*(e - p*p/e)
        proper += t*sqrt(1 - (p/e)**2)
        if i < len(pulses):
            e -= abs(pulses[i])
            p -= pulses[i]
    return action, proper, x, e, p


def controls():
    actions, times, _, energies, momenta = zip(*(
        history(order, [1, 1, 1]) for order in permutations((1, -2, 3))))
    assert set(energies) == {14} and set(momenta) == {-2}
    assert (min(actions), max(actions)) == (F(13108, 255), F(18052, 323))
    print("P057 direct permutations", min(actions), max(actions), min(times), max(times))
    a, b = history((1, -2), [0, 1]), history((-2, 1), [0, 1])
    assert b[2]-a[2] == F(13, 36) and a[0]-b[0] == F(25, 18)
    a = history((1, -2), [F(1, 4), F(9, 64), F(39, 64)])
    b = history((-2, 1), [F(5, 7), F(2, 7), 0])
    assert a[2:] == b[2:] == (F(1, 14), 7, 1)
    assert b[0]-a[0] == F(19, 14)
    print("P066 common event, variable durations", a[2:], "positive action gap", b[0]-a[0])
    for q in (F(2), F(2)+F(1, 10**8)):
        plus = (3 if q <= 2 else 0)/q**2
        minus = 5*q**2  # opposite line at lab frequency 1
        pressure, flux_c = plus-minus, plus+minus
        assert (flux_c+pressure)*q**2/2 == (3 if q == 2 else 0)
        assert (flux_c-pressure)/q**2/2 == 5
    print("P065 inclusive threshold and right limit PASS")

    # Initial M=10, U=8. Both agree at all momenta. k=4/5 for each model.
    k = F(4, 5)
    inertia = lambda u: u/k
    additive = lambda u: 10+k*(u-8)
    assert inertia(8) == additive(8) and inertia(9)-additive(9) == F(9, 20)
    for pc in (0, 3, 10):
        gap = lambda m: 9-m+sqrt(m*m+pc*pc)
        assert (gap(inertia(9)) == gap(additive(9))) == (pc == 0)
    # Norm after tangential continuation at z=3/(4k).
    z0 = F(3, 4)/k
    for z in (z0, z0+1, z0+100):
        f = 1+F(1, 4)/k + F(3, 5)*(z-z0)
        assert F(3, 5)**2+(1-k+k*(f-z*F(3, 5)))**2 == 1
    print("P070 matched initial inertia, P071 tangent norm PASS")

    # beta=(0,1/4,1/2), z=(0,1,2), k=1/2. Variable middle rate.
    # In cell one R1 is in (7/8,1). Cell two R1 in (R2+1/8,R2+1/4).
    middle_box = F(4, 5), F(9, 10)
    r2 = F(3, 5)
    intervals = [middle_box, (F(7, 8), 1), (r2+F(1, 8), r2+F(1, 4))]
    intersects = lambda boxes: max(x for x, _ in boxes) < min(y for _, y in boxes)
    assert all(intersects([middle_box, i]) for i in intervals[1:])
    assert not intersects(intervals)
    print("P072 shared noisy sample contradiction PASS")

    # Unit visibility, arbitrary common offset between two templates.
    n = 8192
    for angle in (0, 0.4, pi, 5.2, 2*pi):
        best = min(max(abs(1-exp(1j*(2*pi*j/n+a))) for a in (0, angle)) for j in range(n))
        exact = 2*sin(asin(abs(sin(angle/2)))/2)
        assert exact-1e-10 <= best <= exact+pi/n+1e-10
    print("P073 rotation grid", n, "max discretization allowance", pi/n)

    # Natural units. Integrate the linear interior field contrast from shell inward.
    a, r, dp, G = 2, 0.5, 0.01, 1e-5
    dr = (r-a)/100
    integral = sum(4*pi*G*dp*(a+(i+0.5)*dr)*dr for i in range(100))
    close(integral, 2*pi*G*dp*(r*r-a*a))
    assert integral < 0
    # Finite scalar records, unit noise. Endpoints included.
    states = [(0, 0), (2, 6), (5, 30)]
    risks = []
    for twice_reading in range(-2, 13):
        targets = [y for x, y in states if abs(2*x-twice_reading) <= 2]
        if targets:
            risks.append(min(max(abs(y-d) for y in targets) for d in range(31)))
    assert max(risks) == 3
    print("P068 interior contrast", integral, "P069 worst radius", max(risks))


def publications(first=111, last=121):
    for number in range(first, last+1):
        lab = ROOT / f"experiments/R{number}"
        paper = ROOT / f"papers/P{number-47:03}"
        run = (lab / "RUN-001.md").read_text()
        freeze = "61b8302" if number <= 113 else "d7436e6" if number <= 116 else "61417d0" if number <= 120 else "05e58ac"
        assert freeze in run, lab
        for plan in ["PLAN.md"] + (["EXECUTION.md"] if number < 113 else []):
            path = (lab / plan).relative_to(ROOT)
            assert (ROOT/path).read_bytes() == subprocess.check_output(
                ["git", "show", f"{freeze}:{path}"], cwd=ROOT), path
        registry = json.loads((paper / "registry.json").read_text())
        rows = registry["equations"]
        assert registry["paper"] == paper.name
        assert registry["revision"] == 1 and len(rows) == 5
        assert all(row["check"] == lab.name for row in rows)
        pdf = paper/"paper.pdf"
        pages = subprocess.check_output(["pdftotext", "-layout", pdf, "-"]).decode().strip().split("\f")
        assert len(pages) >= 2 and all(page.strip() for page in pages)
        assert paper.name in pages[0] and "REV 1" in pages[0], paper
        assert all(r["id"] in pages[-1] for r in rows), paper
        assert all((paper/f).is_file() for f in ("paper.tex", "final-equations.tex"))
        assert (paper/"final-equations.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        assert ET.parse(paper/"final-equations.svg").getroot().tag.endswith("svg")
        print(lab.name, freeze, paper.name, len(pages), "pages, five IDs, PNG+SVG PASS")


if __name__ == "__main__":
    controls()
    if sys.argv[1:] != ["--controls"]:
        publications(*map(int, sys.argv[1:]))
