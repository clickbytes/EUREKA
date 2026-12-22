# R161 · Arm 4: finite time origins do not force stationarity

## Claim and scope

Within the R160 split class, finitely many distinct time origins, including overlapping caps, paired signs, and zero-speed controls, do not imply that the selected subsystem is stationary between readings. This is a finite-observation obstruction. It assumes the selected part may exchange energy locally with its complement and does not impose a separate field equation or microscopic interaction law.

## Construction for any finite list

Let the known spatial support lie inside a ball of radius `R>0` in the common material rest frame. A reading with center time `τ_k`, signed boost parameter `β_k` and direction `n_k` is taken on the rest-coordinate plane

`t = τ_k − β_k (n_k·x)/c`.

For a finite list of `N` readings define

`g(t,x)=χ(t,x) ∏_{k=1}^N [ (c/R)(t−τ_k)+β_k(n_k·x)/R ]²`,

where `χ` is a smooth compact cutoff supported strictly inside the allowed spatial ball and inside a finite time interval. The dimensionless polynomial factor is smooth, vanishes pointwise on every measured cap, and is not identically zero: a finite union of planes has empty interior in spacetime, so the cutoff can be chosen to overlap a point outside that union. If convenient, take a smaller open neighborhood of such a point for the cutoff. Repeated planes simply repeat factors. Opposite signs produce distinct factors. A zero-speed reading contributes the factor `[(c/R)(t−τ_k)]²`.

Start with a closed static dust total of energy density `ρ(x)W`, split into selected and complementary shares `ρa₀` and `ρ(W−a₀)`, with `0<a₀<W`. Add `δT^{00}=ε ρ(x)g(t,x)` to the selected part and its negative to the complement; leave all other components zero. Choose `ρ` smooth, nonnegative, and compactly supported inside the ball, with positive support overlapping the chosen cutoff region. The total tensor remains exactly static dust. The two local exchange four-forces are opposite by construction, and there is no flux through the outer boundary. At every measured cap `g=0` pointwise, so both boosted energy and momentum readings agree exactly with the stationary split, even when cap surfaces intersect or lie close together. Away from the finite measured union, the selected share varies in time.

Because the support is compact, `g` is bounded there. The baseline shares have a strict DEC margin; choosing `|ε|` small enough keeps both energy densities nonnegative (indeed strictly positive wherever the perturbation is supported), so each pressureless part satisfies the dominant energy condition. The perturbation amplitude has no positive lower bound from the readings: it may be arbitrarily small and nonzero. No lower bound on temporal support width follows either; smooth cutoffs can be placed in an arbitrarily small open region off the measured planes. This construction needs a nonzero support region (`R>0`) and does not establish a spherical/radial perturbation when the measured directions are arbitrary.

## What repetition would need to establish stationarity

Repeated readings can constrain a finite set of cap integrals. They do not constrain the open spacetime between those caps without additional regularity or dynamics with quantitative bounds. Overlap does not help against this pointwise-null construction: every factor vanishes on its associated full cap, not merely at its center. The known support radius makes the tilts' time extent finite (`|t−τ_k|≤|β_k|R/c`), but does not close the gaps in the finite union or force the split to be constant. Even if the measured intervals overlap, the finite union of cap hypersurfaces remains a set with empty interior.

The result does not say that arbitrary repeated readings can be matched under a prescribed minimum exchange amplitude, minimum time scale, spherical symmetry, or a fixed constitutive law. Such constraints would be new premises and could change the conclusion. Nor does the constructed local exchange specify a realizable material mechanism.

## Exact check

Run `.venv/bin/python experiments/R161/epochs.py`. The script uses exact SymPy substitutions to verify vanishing on paired signed caps and a zero-speed cap, overlap-safe pointwise cancellation, and a nonzero off-cap witness. Compact cutoff, dominance, and the finite-union argument are analytic conditions stated above; the script does not numerically sample a spacetime region.
