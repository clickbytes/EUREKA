# R173 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) ed4ca22. One matched event. All logs below use dimensionless ratios. These are deterministic checks of the stated raw error box.

## F01–F02 · One record

For readings z and candidate F write dᵢ = ln[(zᵢ/z_C)/(Fᵢ/F_C)] = eᵢ − e_C. Keep d_C = 0. Every representation is eᵢ = dᵢ − t with t = −e_C. The entire feasible shift interval is

    maxᵢ(dᵢ − bᵢ) ≤ t ≤ minᵢ(dᵢ + bᵢ).

Comparing every lower endpoint to every upper endpoint gives exactly |dᵢ − dⱼ| ≤ bᵢ + bⱼ. Every t in the interval reproduces the ratios. If absolute representatives z in Hz are supplied, the corresponding common frequency is (z_C/F_C) exp(t). Referencing B subtracts d_B from every dᵢ and t, preserving the errors. A noiseless channel pins t to its residual. Two noiseless channels must agree. For b = (0,2,1), d = (1,−1,0) forces t = 1 and e = (0,−2,−1). Referencing B gives d′ = (2,0,1), t′ = 2.

## F03 · Two record sets

Let Δᵢ = ln(Fᵢ/Gᵢ). Common readings require Δᵢ = c + eᵢᴳ − eᵢᶠ for some log scale difference c. Conversely choose any c in the intersection of [Δᵢ − 2bᵢ, Δᵢ + 2bᵢ], take eᵢᴳ = (Δᵢ − c)/2 and eᵢᶠ = −eᵢᴳ, and multiply G by exp(c) relative to F. This constructs a common reading. The sets are disjoint exactly when some |Δᵢ − Δⱼ| > 2(bᵢ + bⱼ). Rescaling either candidate translates Δ and c equally. With b = (0,2,1) and Δ = (0,4,0), c = 0 gives opposite errors ±(0,2,0). The unchanged noiseless channel fixes the scale. Increasing 4 strictly destroys contact.

## F04 · Marginal failures and endpoint checks

At unit bounds, d = (2,−2,0) passes both marginal tests against C. The first channel demands e_C = −1, the second e_C = +1. Equivalently 4 > 2 on A/B. The endpoint d = (2,2,0) works with e = (1,1,−1). Thus a raw realization implies marginal compatibility, while the converse fails. Even a feasible record does not bound the actual common error, since adding a constant leaves all ratios unchanged.

For Δ = (3,−3,0) each marginal candidate displacement has magnitude 3 ≤ 4. The midpoint would pass the two marginal tests under either candidate. Yet 6 > 4 on A/B excludes every common record. At Δ = (2,−2,0), c = 0 and opposite errors ±(1,−1,0) give true contact. Even Δ = (4,4,0) works with c = 2 and opposite errors ±(1,1,−1).

## F05 · Reciprocal candidates

Only D changes, by Δ_D = 2k ln Y. Therefore strict separation requires and suffices that |k| ln Y > b_D + min(b_A,b_B,b_C). The best unchanged comparison need not be the plotted reference. At equality for positive k, set c = twice the minimum unchanged bound. The split in F03 assigns G errors equal to minus that minimum on A,B,C and +b_D on D. Negate them for negative k. At k = 0, or for STO rates independent of y at fixed x, the shapes coincide. This test assumes fixed candidates. For uncertain candidates, separation of the two unions requires checking every allowed cross-pair.

All five controls pass under the frozen assumptions. No physical acceptance is inferred.
