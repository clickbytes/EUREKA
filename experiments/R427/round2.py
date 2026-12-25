"""Second-round fixes accepted by the coordinator. Usage: round2.py STO_TREE (run in EUREKA root). Stops if any text is not found once."""
import json, sys
from pathlib import Path
S = Path(sys.argv[1])
def rep(p, o, n):
    t = Path(p).read_text("utf-8"); assert t.count(o) == 1, (str(p), t.count(o), o[:70]); Path(p).write_text(t.replace(o, n), "utf-8")
for e in json.loads(Path("experiments/R427/review-edits.json").read_text()):
    f, n = e["file"], e["new"]
    if "up to a term at the two ends; a place" in n:
        n = n.replace("Its postulate now speaks of isolated bodies:", "Its postulate now speaks of isolated bodies of bounded size:").replace("up to a term at", "up to a bounded term at")
    if n.startswith("and it is shown only"): continue            # superseded by the sentence below
    rep(S/f[5:] if f.startswith("stob/") else f, e["old"], n)
th, th2, br, fig = S/"docs/theory.md", S/"docs/theory-space.md", S/"docs/bridges.md", S/"tools/figures.py"
rep(th, "Time is broken scale: the duration carried by an isolated body is the scale breaking accumulated by the whole body, ∫(−T) d⁴x / Mc², up to a term at the two ends of the history.", "Time is broken scale: for an isolated body of bounded size, the scale breaking accumulated by the whole body, ∫(−T) d⁴x / Mc², is the proper time of its centre of energy, up to a bounded term at the two ends of the history.")
rep(th, "for the proper time of the body's centre of energy** (flat spacetime, conserved symmetric stress, M > 0, nothing entering at infinity, size bounded;", "in this scope** (flat spacetime, conserved symmetric stress, M > 0, nothing entering at infinity, and a body that is static or periodic, or of bounded size with non-negative energy density and causal energy flow;")
rep(th, "with O2 it becomes C3:", "with P1 and P2 it becomes C3:")
rep(th, "P1 to P3 prove it for classical point matter in any motion, E6 for stationary", "it is proved for classical isolated bodies of bounded size (finite-time E6); P1 to P3 give the particle-by-particle statement for point matter in any motion, E6 the case of stationary")
rep(th, "Proper time is accumulated scale breaking (P1, E3)", "A particle's proper time is accumulated scale breaking (P1, E3)")
rep(th, "For m = 0 it is 0 × ∞: light carries no time (P3).", "For m = 0 it is 0 × ∞: a massless particle has no proper time (P3).")
rep(th, "With v = 0 the classical clock stops, but", "With v = 0 the trace of free particles vanishes, but")
rep(br, "O2 (\"duration is accumulated scale breaking\") is the statement that would link them, and it is unproved beyond dust.", "A statement that duration in general is accumulated scale breaking would link them. O2 is narrower (isolated bodies of bounded size) and does not.")
rep(th2, "O1, flat space, whole isolated classical bodies |", "O1, flat space, isolated classical bodies of bounded size |")
rep(th2, "| O6 observability | O2, O3 |", "| O6 observability | E6, O3 |")
rep(S/"docs/summary.md", "whole isolated body whose size stays bounded,", "whole isolated body whose size stays bounded (with non-negative energy density and causal energy flow),")
rep(S/"docs/correspondence.md", "By P1 the clock's accumulated scale breaking is Mτ:", "So the clock's accumulated scale breaking is Mτ:")
rep(S/"proofs/duration.py", "duration as accumulated scale breaking (postulate O2), for classical point matter.", "accumulated scale breaking particle by particle, for classical point matter (see postulate O2).")
rep(S/"proofs/theory_space.py", "light carries no time", "no proper time")
rep(S/"CONTRIBUTORS.md", "| O2 (\"duration is accumulated scale breaking\") |", "| O2 |")
rep(S/"docs/decision-o5.md", "the global form loses", "the minimal global form loses")
rep(fig, "scale (P1 to P3)\"", "scale (finite-time E6)\"")
rep(fig, " (\"O2\", \"O5\"),", "")
rep(fig, "below %.1f × 10⁻¹⁷ per year (N5)", "below %.2f × 10⁻¹⁶ per year (N5)")
rep(fig, "% (drift * 1e17)", "% (drift * 1e16)")
rep(S/"proofs/duration.py", "zero for every trajectory: light carries no\n    duration, in agreement", "zero for every trajectory: it adds nothing\n    to the trace, in agreement")
rep(S/"proofs/duration.py", "is worded for whole isolated bodies", "is worded for whole isolated bodies of bounded size")
