# R430 · Open STO proposals 11 and 15: outcome

E-385 · 2026-12-25 · One AI reader, not blind. GitHub read only.

Heads: #11 `8338f5672cfd47652d79cf6a3f6617c21a795bfb`, #15 `b6afc6585b7673bc3b98d76ac459cf52f4e7e346`. Compared with corrected text `0d916c3ca3f66aac8c720b1e1f987b78e4ff3c77`; GitHub main was `27f8d868ed16cc121bd908dd641cb5859611d6a4`.

Both add one new file and merge cleanly (`git merge-tree --write-tree 0d916c3 <head>`, exit 0). Neither quotes the old drift bound or contradicts the corrected O2, O5, O6 or thorium wording. Relative links resolve by hand check.

## #11 `docs/proposal-frame.md`: revise

Proposes, for the author, how the Jordan/Einstein frame choice relates to the theory's changes of units and renormalisation scale, and what would fix AVED's share alpha. Adopts nothing.

Checked: w = 1 - alpha x/(1+x), the tilts s, the four rho formulas and their pivot values. The quoted B7 and E2 wording matches the corrected text.

Main problem (sections 4 and 6). mu = phi/Omega^alpha is the field-dependent point where the running coupling is read, not the regulator. Alpha says in which frame the fixed reference scale is constant. If the regulator follows the Planck mass, the logarithm depends on phi/(Omega M), so alpha = 1 in any units. A dimensionless ratio cannot depend on the unit system. So "units of mu decide" (item C), and "Jordan units give alpha = 0", do not follow. The nearly constant table entries are both the same invariant, phi/(Omega M).

Changes: rewrite the second half of section 4; drop item C and the Jordan-units branch in section 6; drop or restate the unit check in section 7; give one year for McDonald (2023 in section 3, 2024 in section 5).

## #15 `docs/material-evolution.md`: revise (small)

Proposes a research note separating proper time, material history and biological ageing, with control tests. Claims no new effect.

Checked: twin numbers (gamma 5/3; 3, 6, 9, 12, 18), relaxation endpoints and difference, half-life means, the two energy derivatives, the log-ratio expansion, and the 3.4 MHz scale in the linked time-matters note. No biological claim goes beyond its evidence.

Main problem: the local labels H1 to H8 collide with the registered propositions H1 to H12 in `docs/theory.md` (its H8 is a bound on Lambda). A disclaimer on line 3 is not enough.

Changes:
- Relabel H1-H8 and R01-R15 (for example Q1-Q8, T01-T15).
- Line 28: say that kinematic plus gravitational dilation in the NASA Twins Study is only milliseconds (about 3e-10, my estimate), so no biomarker there could resolve it.
- Line 26: replace "Immunity would require..." with a plain sentence.
- Line 36: add the constant v/Lambda premise of E9.
- Line 38: say that the corrected O2 covers isolated bodies of bounded size only, so it says nothing about a living organism.

## Not checked

The cited papers and web links (PubMed and journal identifiers from memory only); AVED's code, n_s, r and sigma values; coordination notes of clickbytes/clickbytes; the test suite on the merged trees.
