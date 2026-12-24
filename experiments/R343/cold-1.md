# Cold read 1 of the STO table

Read: table.md and the STO repository at its checked-out state. I did not verify the commit. No scripts were run. "CHECKED" means rederived by hand or read line by line.

## Row 1. Principle
1. Mostly clear. Undefined: admissible, change of description, reference clock, labelling of a history, renormalisation scale.
2. NOT CHECKABLE. It is a definition.
3. Kind: definition for the first quote. "There are five and they belong together" is a premise.
4. "Admissible" is not defined, so the list does all the work. The five overlap: relabelling a history is a coordinate change, and the source says changes 2 and 5 coincide with a regulator.
5. "none" is right.

## Row 2. Selection rule
1. No. Undefined: absolute structure, causal class. "Objective theory" is not row 1's "objective statement".
2. CHECKED for the counting only. hbar, c, G, v, Lambda_QCD have rank 3, so two ratios. The rule itself is not derived.
3. Premise. Right.
4. The fine-structure constant, Yukawa couplings and Lambda in Planck units are also fixed constants. By the same rule they should be fields. The source argues only about ratios of scales. Row 7 holds alpha fixed, against the spirit of the rule.
5. "none" is right. A constant field and a very weakly coupled field look the same.

## Row 3. O1
1. Partly. Undefined: "carry", "breaking of scale".
2. CHECKED for the trace values (dust -rho, radiation 0, Maxwell 0 in 4D). NOT CHECKABLE for "matter does not carry causal structure" (imported).
3. Premise. Right.
4. T is not invariant under a change of units (row 1, change 2). It rescales. Only "T is zero or not" is invariant. Matter also bends light cones, so "not carried" needs a meaning. G and Lambda break scale too.
5. "none" is right.

## Row 4. O2
1. No. Undefined: broken scale, objective duration, order, "carried by matter".
2. CHECKED for point matter. T = -(m/gamma) delta, so the integral of -T is m times proper time.
3. Definition. Right, plus a known identity.
4. The integral is an action (mass times time), not a time. Two equal particles on one path give twice the "duration". Minus T is negative when p > rho/3, so the "duration" can run backwards. Two black holes orbiting in vacuum keep time with T = 0; the words "carried by matter" only define this away.
5. "none" is right.

## Row 5. O3
1. Yes, roughly. Undefined: beta-functions.
2. WRONG as worded. The algebra is right: M = c Lambda gives M = -beta dM/dg. But the sentence lists the strong scale Lambda_QCD among the classical masses. The same source says that part is entirely quantum running.
3. Known theorem (trace anomaly). Right for the anomaly. "Two sources" is a simplification.
4. The source's own T2 breaks "two sources": a massless scalar with xi not 1/6 has trace (6 xi - 1)(d phi)^2. It has no mass and no running. The Planck mass and a heavy Majorana mass are further scales.
5. "none named" is right.

## Row 6. O4
1. No. Undefined: foundation, self-coupling, beta-function, F1, F2. It is not said what it is a foundation of.
2. NOT CHECKABLE by reading. D3 and D4 are three-loop numerics.
3. Premise. Right.
4. In the Standard Model alone it fails at measured masses (source: lambda(M_Pl) = -0.0103). It survives only with unseen new fields. No other row uses it.
5. "none" holds only because new fields may be added. Without them, the top and Higgs masses contradict it.

## Row 7. S2
1. Yes. Undefined: Higgs-made fraction is clear enough with f = bv/m.
2. CHECKED. d ln m = f d ln v + (1 - f) d ln Lambda. Subtract A and B.
3. Known result (calculus on an assumed mass form). Right.
4. Hidden premises: a and b constant, alpha fixed. Real clock frequencies are not masses (hyperfine depends on nuclear g-factors), so f is then not a mass fraction.
5. Holds only if alpha is measured to be fixed. Otherwise a mismatch is blamed on alpha. It needs two detected drifts and f values known well enough.

## Row 8. O6
1. Partly. Undefined: "time carried by matter".
2. WRONG as quoted. S1 shows only that ratios of masses ignore a common scale. A common change of all masses against M_Pl shows in an atom-versus-orbit comparison. The source's own E8b uses light bending to bound a universal scale variation.
3. Known theorem, but only after "among matter clocks and matter bodies". The premises say this; the quote does not.
4. The two cases above are the counterexamples.
5. A change not following S2 would contradict the two-origin model with alpha fixed. An alpha drift is the escape.

## Row 9. GR as the frozen case
1. No. "Changes 2 to 5 frozen" is unclear: one freezes quantities, not changes of description.
2. NOT CHECKABLE in full. E7 checks only that mass ratios are constant when v/Lambda is. It puts G in by hand and says nothing about Lambda or field equations.
3. Limit. Right.
4. Constant ratios do not give GR alone. An extra field that does not move the ratios is still allowed. The source's E8b needs a separate light-bending bound for this.
5. "none" is right.

## Row 10. O5
1. Yes, with the glossary. Undefined: "history of matter" (it is a 4-volume average over all past and future).
2. CHECKED. G = kappa(T - g<T>/4) gives Lambda = kappa<T>/4, and the averaged trace gives <R> = 0.
3. Premise. Right.
4. It needs a finite history. An ever-expanding universe has no average. In the local form a free constant makes the equation say nothing.
5. "none" is right. That also means the local form has no content here.

## Row 11. Closed space
1. Yes. Undefined: self-consistent history, H5, H6.
2. CHECKED, by a shorter proof. R = 6(dH/dt + 2H^2 + k/a^2), so
   integral of R a^3 dt = 6 [a^3 H] from start to end + 6 integral of a (k - adot^2) dt.
   If the history starts expanding and ends contracting, the bracket is zero or negative. For k <= 0 the whole is then negative, so <R> = 0 is impossible. This needs no equation of state, only finite integrals.
   For H5 alone: Wallis integrals give 2(1-w)/(1-3w), which I confirm.
3. Own proof. Right for flat space. The open case in the source is numerical and dust only, so the quote claims more than its named support. My line above closes the gap.
4. Isotropy is essential. With shear (a flat anisotropic universe) R gets a positive term and the argument fails. The premise "uniform" covers this, but the real universe is only roughly uniform.
5. Yes. A robust Omega_K > 0 would contradict it, assuming the observed patch stands for the whole. Current 2.1 sigma does not. The source also says Omega_K >= 0 ends it; flat cannot be established by measurement.

## Row 12. Bounds today
1. No. Undefined: non-universal scale breaking, per unit potential, recombination shift, switch-off. "Breaking below" should name ln(v/Lambda_QCD).
2. CHECKED. Free fall: eta limit 7.0e-15 over a charge difference 2.8e-3 gives 2.5e-12. Clocks: (8 + 2 x 36)e-18 / 0.952 = 8.4e-17. The inputs from papers were not checked.
3. Test. Partly: it is a summary of existing limits.
4. The free-fall number assumes one light field, long-ranged, linearly coupled and sourced by the Earth. The clock number assumes fixed alpha and ignores how the caesium g-factor depends on quark masses.
5. No, not as written. A detection above the bound would show the effect O6 describes and show the old experiments wrong. O6 sets no upper limit of its own. Only a detection that breaks S2 could hurt it.

## Overall
The theory says that only statements unchanged under five kinds of redescription are physical, and that matter's time is its breaking of scale. It asks that the ratios of the Higgs and strong scales to the Planck mass be fields, so clocks of different composition could drift. It takes over vacuum-energy sequestering, which in its global form requires closed space and a recollapse, and it adds a postulate on the Higgs coupling. Against general relativity plus the Standard Model, the new content is a possible dilaton-like drift of any size (including zero) and, only if the author picks the global form, a bet on closed space; both ingredients are already known, and the flat/open exclusion looks like the one fresh result. I would read on for row 11 and the bounds table, but not expecting a new theory until one row can fail on a number the theory itself fixes.
