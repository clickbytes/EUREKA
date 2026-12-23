# R195 · Independent hand review

2026-12-23 · [Plan](PLAN.md) bb87343 · [Run record](RUN-001.md). I derived the contact laws before reading the draft. These results concern a point contribution at one fixed energy across segments in one laboratory.

**F01 · Pass.** With z = dτ/dt, integration against dτ gives ⟨1/z⟩_τ = T/τ_f. The measured ratios recover proper-time moments μ = 1/X and V = Y/X−μ². Independently I = E∫z² dt = Eμτ_f in J s. Thus q = rμ. An absolute reading of the constant channel would supply extra information.

**F02 · Pass.** Averaging (z−a)(b−z) gives the upper variance bound. Finite jumps permit the endpoint law at equality. A singleton band or an edge mean requires V = 0, where r = μ follows without dividing by the distances to the band edges.

**F03 · Pass.** The sign of 1/z−Q is that of p−z off its contact nodes. Thus the law using a maximizes H and minimizes r. The law using b reverses these roles. Each extremizing distribution is confined to its contact pair. Interpolate H with proper-time fractions before converting each weight w to w/(zH) in lab time. This gives a finite realization with at most four segments, including rest at z = 1. No displacement constraint enters.

**F04 · Pass.** For X = 8/5 and Y = 29/40, μ = 5/8 and V = 1/16. The [two schedules](construction.md) have lab fractions (38,27)/65 and (54,11)/65. Averaging z gives 19/40 and 11/20 respectively. Multiplying by μ yields 19/64 and 11/32 for q. A reciprocal channel relative to A gives H and relative to B gives H/μ, so either determines r.

**F05 · Pass.** The unit-ratio mass example uses a band containing 1. For an arbitrary band, the [frame audit](sources.md) keeps any allowed mass ratio fixed while changing speed, leaving all calibrated ratios unchanged. Without fixed energy the trace still gives r if the mass reference, I, T and μ are known. With an unrelated thermometer at fixed energy, only the kinematic interval [a,b] follows from the mass band and ratios alone.

The original replay stalled while expanding the full mixed rational expression. I interrupted that superseded process. The revised control checks mixture interpolation separately from the contact formulas and passed `.venv/bin/python -B experiments/R195/check.py`. The chapter draft agrees with the hand controls. No dynamical mass-change law or physical transition calibration follows.
