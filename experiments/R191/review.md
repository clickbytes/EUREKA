# R191 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 7ef5f8a · [Run record](RUN-001.md) · [Sources](sources.md). I derived the tests before reading the draft. The controls were visible. These conclusions assume calibrated local laws, real unwrapped cycles, continuity on the same positive proper-time window, compatible endpoints and no imposed rate limit.

**F01 · Pass.** Dividing the integrated normalized rates by their B mean μ gives X = 1/μ and Y = ⟨g⟩/μ. The B-weighted average of the instantaneous normalized ratios gives the same quantities. For g = x² this gives V = (XY−1)/X². For g = (1+x)/2 it gives only Y = (1+X)/2. Reject nonpositive readings and any μ outside the band in either arm. No ordering, waveform or absolute count is needed.

**F02 · Pass.** For nonconstant continuous x in [m,M], the image contains an interior value and its preimage of the open interior has positive duration. Thus LR−V = ⟨(x−m)(M−x)⟩ is strictly positive. A pair of endpoint atoms could attain equality only after dropping continuity. If V = 0 the sole path is μ throughout, so both endpoints must equal μ even when the containing interval is wider.

**F03 · Pass.** The centered moment matrix on −L,0,R has determinant LR(L+R). The [interpolation construction](construction.md) compensates for every ramp contribution, including signed interpolation weights. Its ε is a time fraction. Independently, for the four linear joins of duration T/16 each in check.py, symmetry cancels the first centered moment. The joins supply 1/48 to the second moment and the waits supply 5/48, totaling 1/8 exactly.

**F04 · Pass for the feasible positive-variance branch.** Require ℓ < μ < u and 0 < V < AB before dividing. If ab > V the endpoint hull works. Otherwise a relaxed optimum has LR = V and minimizes L+V/L on the stated clipped interval. At ab = V a minimizing continuous path is still impossible. Interpolation toward (A,B) strictly increases the product and F03 preserves exact moments throughout the approximating sequence. With A = 1/4, B = 1, a = b = 0 and V = 1/8, the infimum is 3/4 at the excluded contact (1/4,1/2). At V = 0 use F01 directly, never the contact formula. Multiply dimensionless widths by θ₀ for kelvin.

**F05 · Pass.** For an interior mean the affine infimum a+b is attained when endpoints strictly straddle μ or both equal it. A one-sided displacement requires a nonzero excursion across μ, arbitrarily small without a rate bound. A band-edge mean forces constancy in either arm. The [source audit](sources.md) uses local symbols L,H for hull endpoints, equivalent to μ−a, μ+b in the run notation. The control (1,9/8) gives the unattained quadratic span θ₀/√2 and rejects the affine law. At (1,1) the two laws disagree on whether variation is possible.

The exact replay `.venv/bin/python -B experiments/R191/check.py` passed. The [baseline](execution-baseline.txt) predates the new controls. No experimental or novelty inference follows.
