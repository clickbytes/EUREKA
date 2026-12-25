# R419 · Independent review of the sharp count interval

2026-12-25 UTC · 03:08:35 read derivation · 03:08:41 checked the inverse map directly. Recovered separately at 03:09:54 UTC after two reviewers had used the same filename. The other [review](review.md) is preserved.

The Cartesian differential is ΠdQ=sin θ cos θ dI+2I cos² θ dθ. Removing d(I sin θ cos θ) leaves I dθ with the stated endpoint convention. The two angular velocities have matching mixed derivatives ωg(1+gP). This confirms backreaction even though θ′=ω at P=0. The positive lower bound on E controls I,P. The inverse angular shear preserves both momenta, which prevents an all-input closed reset leaving every other coordinate unchanged. Metric variation at fixed canonical coordinates only differentiates H ds and produces the claimed zero trace on every smooth background.

**Independent calibration bound.** For the displayed run near 9π/10 use u=Y′=(1+11P)/10>0 and a=θ′=1+P+P²/2. Eliminating the unknown length gives N=(Y_true/π) a/(2u). On |P|≤1/200 the numerator of (a/u)′ is 11P²/20+P/10−1<0. Hence with Y_true/π between 44/50 and 46/50 the extrema occur at opposite corners. Exact symbolic substitution gives

    4 < 884411/211000 ≤ N ≤ 1830823/378000 < 5.

Even the largest inferred Δσ is below 10π since 0.92/0.0945<10. Both corners are feasible under the stated independent error caps. This verifies the completed-cycle classification without using the author's triangle estimate. At the stated preparation the extra 20π segment advances θ by 10 turns and Y by one. Both endpoints recur with no record of that interval. The equal-readout preparation at P=√3−1 instead changes the initial momentum and therefore only defeats the restricted observation map. The added register demonstrates a conditional finite-range channel with external calibration. No robustness to uncontrolled action variation, entropy production or experiment follows.

03:09:07 UTC · Root replay `.venv/bin/python -B experiments/R419/check.py` failed at line 27 in the development control. Substitution P=−gωI gives (gP)²=g⁴ω²I², so the cubic energy term needs g⁴ instead of g². The author corrected the target by 03:09:18. At 03:09:20 the same command passed F01–F05 and passed again on recovery at 03:09:54. The correction affects the control, leaving the finite gate derivation unchanged.
