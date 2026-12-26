# R563 independent review · E-520

Reviewed draft at `ebb5a32` against BH1–BH5 and the four-reading R554/AY targets. Verdict: the point-gate fifth contrast and its one-versus-mixture witness are correct. It does not establish a finite-exposure five-reading theorem or identify three masses. Several target items remain partial or open as the run record says.

## BH1 · Fifth-reading algebra

For one mode let \(z=\sin^2p\), so \(\sin^2(jp)/j^2=[1-T_j(1-2z)]/(2j^2)\). The fifth reading has
\[
\frac{\sin^2(5p)}{25}=z-\frac{16}{5}z^2+\frac{256}{25}z^3-\frac{256}{25}z^4+\frac{256}{125}z^5.
\]
Combining readings with row \((105/128,-15/8,405/256,-5/8,25/256)\) cancels the constant and powers \(z,z^2,z^3,z^4\), leaving exactly \(z^5\). In full, the four rows annihilate the common zero and return \(z^2,z^3,z^4,z^5\), respectively; summing modes gives \(d_k=\sum_i A_i z_i^{k+2}\). The new fifth coefficient is consistent with the first four and the exact checker reproduces the rows.

## BH2 · Positivity and endpoints

With \(w_i=A_i z_i^2\), the four outputs are moments \(m_0,\ldots,m_3\) on \([0,1]\). The displayed inequalities are necessary: nonnegative moments, \(m_0-m_1,m_1-m_2,m_2-m_3\), and the Hankel minors. They are not a complete stated sufficiency classification. At z=0 a finite A is invisible, so the warning about deleting zero-node quadrature mass is needed. Add explicit singular cases (zero mass, one node, endpoint nodes) if BH2 is to claim a full positive supported moment test; as written it correctly labels itself partial.

## BH3 · What five readings prove

For the listed nodes and weights, \(m=(13/12,7/15,79/300,521/3000)\), and \(m_0m_2-m_1^2=27/400>0\). A one-node sequence has zero determinant, so this is a valid strict point-gate separation from every single mass, independent of the common offset. It is not a three-mass certificate. The orthogonal monic quadratic construction is the correct two-node Gaussian quadrature argument when the Hankel matrix is positive definite (positive measure with at least two distinct active nodes); its roots lie in the convex hull and weights are positive. State the needed nondegeneracy and handle singular cases separately. This establishes that these four moments compress to at most two nodes, not that every arbitrary record with only four moments has a unique two-node representation.

## BH4 · Finite exposures and R554/BC targets

The point polynomial identity does not survive arbitrary exposure averaging: \(\int \sin^2(jpr)/(jr)^2d\rho(r)\) is generally not polynomial in \(z=\sin^2p\). Hence neither the moment determinant nor the three-to-two compression transfers to finite gates. R555/R556 may supply related four-reading bounds, but they do not fill the missing five-reading finite-width derivation unless their exact premises and a fifth row are shown. The required correction is to mark BH4 unresolved and avoid describing the point witness as an exposure result (the current draft does this correctly).

Against R554/AY1–AY5: the common zero cancels for the point contrasts; the regular-origin sine branch is the model being tested; the four-reading variance is recovered as \(d_0d_2-d_1^2\), and the fifth reading adds \(d_3\). The R554 equal-frequency and \(p,\pi-p\) aliases remain: all such phase aliases map to the same z, and additional readings at integer multiples of T do not distinguish them in this model. R554's finite-width correction and temporal-origin/gain caveats also remain applicable. R563 must not imply five readings resolve these aliases or count physical fields/masses.

## BH5 · Error row

The absolute coefficient sum of the fifth contrast is 5, so independent or arbitrarily correlated per-reading errors bounded by e imply \(|\delta d_3|\le5e\) by the triangle inequality. Likewise apply each row's own L1 norm (2 for d0, 3 for d1, 4 for d2, 5 for d3). This is only a componentwise perturbation bound; a strict determinant witness needs a propagated joint bound on \(d_0d_2-d_1^2\), including nominal moment magnitudes and error in all three contrasts. The draft properly does not claim that result. Required correction: keep BH5 partial and do not call the point witness robust to nonzero errors.

## Exact controls

Command: `.venv/bin/python -B experiments/R563/check.py` (Python 3.12.16; SymPy 1.14.0; recorded execution commit `f8aee60aead5e69567b57982bde467b45ae1ccef`). Exit 0. Full output in `experiments/R563/results.txt`: PASS exact five-reading contrasts; PASS strict point-gate witness (27/400); PASS exact three-atom contrast controls. No failed controls. The checker verifies the row identities and supplied witness, not Gaussian quadrature prose, completeness of BH2, finite gates, or error robustness. The current notes/run correctly leave BH2 sufficiency, BH4 and sharp BH5 unresolved.

## Mandatory corrections before stronger claims

- Keep “point-gate” in every BH1/BH3 conclusion and retain the explicit BH4 limitation.
- Do not infer three masses from five readings; the four zero-free contrasts are compatible with a two-node rule for the stated positive three-node example.
- If asserting a robust separation, derive a joint determinant/error margin; L1 propagation alone is insufficient.
- If asserting complete moment realizability, add singular and endpoint sufficiency cases and prove the finite-amplitude mapping at z=0.
- Keep R554's origin, gain, regularity, and phase-alias premises explicit; these are conditional model statements, not STO consequences or empirical identification.
