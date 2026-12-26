# R516 · Shared-reference clock comparisons

E-473 · 2026-12-26 · analytical note against frozen plan `3795163160eb8c06a8b5e36dac06f7ff4a360dc3`. Development sources: [R511](../R511/NOTES.md), [R512](../R512/NOTES.md), [R513](../R513/NOTES.md), [R440](../R440/NOTES.md), and [R444](../R444/NOTES.md). No measurements, simulations, or new sensitivities are introduced. All signal conclusions below are conditional on the explicitly stated linear response model.

## Conventions and boundary

Use co-located clocks and a common proper-time coordinate. A calibrated log frequency reading is dimensionless. Let the small dimensionless drivers be
\[
 x=(r,a)^T,\qquad r=d\ln(v/\Lambda),\quad a=d\ln\alpha.
\]
For species \(i\), write \(d\ln f_i=s_i^T x\), with \(s_i=(k_i,A_i)^T\). Each \(A_i\) is the full alpha sensitivity for that transition, including relativistic and nuclear contributions when applicable; coefficients are dimensionless model inputs, not inferred here. For an oriented ratio \(i/j\),
\[
 y_{i/j}=d\ln(f_i/f_j)=(s_i-s_j)^T x.
\]
An instrumental/reference log error \(q_j\) enters a reading against clock \(j\) as \(y_{i/j}^{obs}=y_{i/j}+e_i-e_j\). Ratios are simultaneous enough to share the same reference error; any non-common time-dependent error invalidates cancellation. Finite exposures, gravitational redshift mismatch, transfer links, and species-specific systematics are outside this model.

## N1 · Oriented network ratios

For clocks O1, O2, C, and S read against C, the rows are \(y_{O1/C}\), \(y_{O2/C}\), and \(y_{S/C}\). Reversing an edge reverses both the response row and its noise. A cycle is an identity: \(y_{i/j}+y_{j/k}=y_{i/k}\). Thus a connected network has only \(n-1\) independent instantaneous ratios; adding edges supplies consistency checks or noise averaging, not new independent species contrasts. Exact check: N1.

## N2 · Signal and nuisance directions

For m non-reference clocks against one reference, stack their rows in a matrix \(D\), where each row is \((s_i-s_C)^T\). The driver signal is \(Dx\). A single common reference error adds \(-q_C\mathbf 1\) to every row, while independent readout errors add an unrestricted vector \(e\). A contrast matrix \(L\) cancels the shared reference exactly iff \(L\mathbf1=0\); it preserves a signal component iff \(LDx\ne0\). If the only nuisance is common reference error, the projected design is \(LD\). If every row has an arbitrary independent error, no exact cancellation is possible without additional assumptions or measurements. A zero signal column or collinear columns leave the corresponding drivers unidentified. Exact checks include zero and rank-deficient cases.

## N3 · Optical–caesium case and corrected source assumptions

Let O be an optical reference with \(s_O=(1,A_O)\). For Cs, the R440 correction gives \(s_C=(1.954,A_C)\) relative to \(\Lambda\). Here \(A_O\) and \(A_C\) are transition-specific full alpha sensitivities, including relativistic and nuclear terms; R440/R444 do not supply their differential value. Thus
\[
 s_{C/O}=(0.954,A_C-A_O),\qquad s_{O/C}=(-0.954,A_O-A_C).
\]
The illustrative assignment \(A_C-A_O=2\) is only an idealized hyperfine exponent-minus-zero-optical-exponent example, not an actual Cs differential coefficient. At fixed alpha, Cs/O reads \(0.954r\), as in R440; the 0.954 is a *relative* scale sensitivity, not the absolute Cs sensitivity. In the Yb+/Cs application, R444's cited bound is \((3.1+2(3.4))10^{-17}/(0.952+0.002)=1.038\times10^{-16}\,{\rm yr}^{-1}\), under its fixed-alpha and fixed-Yukawa assumptions. It is not a two-driver inference. The two-driver ratio is \(0.954r+(A_C-A_O)a\); attributing all of it to r without fixing or independently measuring a is invalid. The clock readout is dimensionless; r and a are rates when interpreted as time derivatives, so the coefficient equation has units of inverse time.

**Correction retained from R440 review:** absolute Cs sensitivity is 1.954; 0.954 is Cs relative to optical. For Th/Cs, the scale coefficient is \(K_q-1.954\), not \(K_q-0.954\). R440 also leaves \(K_q\) model-dependent and not established. No numerical Th sensitivity is selected here.

## N4 · Reference cancellation versus signal cancellation

The oriented difference \(y_{O1/C}-y_{O2/C}=y_{O1/O2}\) cancels shared Cs/reference error. If both optical clocks have the same r coefficient 1, this contrast also cancels r exactly; it retains only \((A_{O1}-A_{O2})a\). Thus an optical/optical ratio cannot test r in this response model, even though it can reject common reference noise. One extra redundant optical quotient cannot solve this: every contrast that cancels an unrestricted common Cs drift has weights summing to zero, and equal optical r coefficients then make its r coefficient zero. Cs/O retains the scale signal \(0.954r\) at fixed alpha but carries the common reference error. To retain r while canceling that error requires a species with a distinct known r response, or an independently measured/bounded reference drift. No performance number follows from these identities.

## N5 · Rank test with a third species or an independent EM channel

With O1, O2, and a third species S all read against C, the common reference nuisance contributes the same additive term to all three readings. Let \(s_{O1}=(1,A_1)\), \(s_{O2}=(1,A_2)\), and \(s_S=(k_S,A_S)\). Two independent reference-canceling contrasts have matrix
\[
 M=\begin{pmatrix}0&A_1-A_2\\ 1-k_S&A_1-A_S\end{pmatrix}.
\]
The drivers are identifiable after common-reference cancellation only if \(\det M=-(A_1-A_2)(1-k_S)\ne0\). Therefore the optical alpha contrast must be known and nonzero, and S must have a known r response different from the optical response. Two rows O/C and S/C alone have an unknown shared Cs error and two driver variables, so they cannot identify r and a without an independent reference-drift constraint. A third species with unspecified coefficients does not guarantee rank. Alternatively, if the reference drift is independently bounded/removed and an independent EM channel supplies a calibrated row \((0,1)\), the scale row \((0.954,A_C-A_O)\) and EM row have determinant \(+0.954\), hence full rank; without the reference-drift constraint this inference fails. If alpha response is unknown, optical alpha coefficients coincide, or an independent nuisance can mimic either row, inversion is not justified. A proposed Th/Cs row has scale coefficient \(K_q-1.954\) after R440's correction, but its uncertain \(K_q\) must remain conditional. The exact checker reports the determinant and singular witnesses; it makes no empirical sensitivity claim.

## Scope and next question

These are local linear-response identities. They do not establish that the drivers vary, that coefficients are stable, or that available clocks reach any precision. Zero driver, zero coefficient contrast, common-mode cancellation, and arbitrary independent errors are explicit failure branches. The R440 Oklo benchmark is nominal and the R444 N5 bound carries its stated fixed-parameter assumptions; neither is repurposed as an instrument noise floor. Next question: whether a measured optical differential alpha coefficient and a stable transfer network can be supplied from a pinned, independently reviewed source.

Reproduce: `.venv/bin/python -B experiments/R516/check.py`.
