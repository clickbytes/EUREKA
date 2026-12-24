# R333 review (independent reviewer)

2026-12-24. Targets: PLAN.md F01 to F04, literature.md, check.py. F04 is frozen; only the note at the end is proposed.

**How this was done.** Not blind: the plan and roadmap were read first; the closure identity was then derived before opening NOTES.md. Opened: arXiv:1508.00631v2 (full text), arXiv:2503.14738 (Table V), arXiv:1807.06209 (eqs. 47a, 47b, Table 4), STO docs/decision-o5.md (lines 19 on) and rows of theory.md, the tops of R324 and R326. `check.py` run: PASS R333. Not done: the 52 quotations were not re-read one by one (check.py tests that they are substrings); the other papers in literature.md were not opened.

## Verdicts

| Target | Verdict |
|---|---|
| F01 the claim | OK. STO is quoted fairly in the parts sampled |
| F02 earlier work | OK for 1508.00631, with wording fixes |
| F03 numbers | OK; two small points |
| F04 class and gates | GAPS and two ERRORS. Needs the dated note |

## OK: the equivalence with a constant in the potential

G + Lambda g = kappa T gives R = 4 Lambda - kappa T. Split the potential as V0 + U. The trace is T = T_rest - 4 V0, so R = 4 (Lambda + kappa V0) - kappa T_rest. Hence <R> = 0 holds exactly when Lambda + kappa V0 = kappa <T_rest>/4, which is the same as Lambda = kappa <T>/4 with V0 counted in T. Premises: Einstein's equation, constant kappa and Lambda, finite integrals, the same region for both averages. Only Lambda_eff = Lambda + kappa V0 is physical. This matters for F04 (findings 1 and 2).

## OK: STO

The notes say the global form is imported and not adopted, quote H8's assumption and "no model ... has been found" (Q40), and include the data update. No sentence found that makes STO claim more than it does.

## literature.md on 1508.00631

Confirmed: global closure, linear potential, matter and curvature, |Omega_k| < 5e-3, Omega_DE about 0.69, no viable solution, solutions only when curvature dominates before the field.

- WORDING. They write wDE + 1 <~ 0.1 (present stage; Planck 2015). No redshift range is given.
- WORDING. Cuts: the text has rho_cut <~ M_Pl^4 in the analytic part and much smaller in the numerics. Replace "Cutoff energy rho_cut far below M_Pl^4, at both ends" by "A physical cutoff rho_cut at or below M_Pl^4, at both ends".
- GAP. Their conclusion has a second condition. Add: "The claim is for a field that drives both the present acceleration and the collapse; it does not cover a collapse caused by something else, such as a negative constant in the potential. Radiation is not included. The argument is an estimate of the integrals plus numerics, not a proof. They say it does not apply to the local version."

## Curvature and dark energy numbers

OK: Planck 0.0007 ± 0.0019 (47b), -0.0106 ± 0.0065 (47a), -0.044; DESI 2.3 ± 1.1, and 1.1, 0.6, 0.8 ± 1.3 (units 1e-3); all Table V values copied in literature.md. Planck base flat values were not checked.

- WORDING. Table V, Pantheon+ wa is -0.62 +0.22 -0.19. Replace "(lower error not read)" by "-0.19".
- WORDING. The closed limit -0.0031 comes only from Planck 2018 + BAO, which assumes w = -1. The DESI rows with free dark energy give a two-sigma closed limit of about -0.0015 to -0.0020. The window is the most generous choice. Say so.
- GAP. "Radiation as measured" has no opened source.

## F04

1. **ERROR (ambiguous).** "The field has -1 <= w <= -0.9". The w of the field depends on how the constant is split between V and Lambda, which the closure does not fix. It must be the w of (field + Lambda).
2. **ERROR (empty instruction).** Price: "with the constant in V free to restore the closure". F04 item 2 and the identity above say a constant in V changes nothing once Lambda follows the closure. It cannot restore anything. Another free number must be named.
3. **GAP, K0 is already decided.** Both halves of "Yes, completely" fail now. (a) V = const with a field at rest, dust and radiation is in the class, and its integral converges (rho a^3 integrable at both ends; R = 4 Lambda for radiation). This is STO H3 when there is no radiation. (b) With cuts, every member expands at the start and contracts at the end, so R324 gives a cut-free necessary condition, closed space. So K0 = "Within limits". "No" is unreachable: a free field moving in V = const is in the class and its integral diverges like the logarithm of the cut (R326, H9). K0 is therefore not a test.
4. **GAP, partly known.** The linear potential sub-case already has a negative answer from Ferreira and Avelino (numerics, their window) and R326 (conditional, |Omega_K| <= 0.001). Neither is a proof for the F04 window, and neither covers an added negative stretch of V.
5. **GAP, K1 "Yes" is probably reachable by shaping** (conjecture, not proved here). Take a near-LambdaCDM history up to today, then shape V after today so that the field ends on a negative plateau, and tune the plateau by continuity about the H3 value. To prove it one must control the field's kinetic term in the collapse and at the bang (STO H13). F04 already says such a history would not support STO. The informative output is then C1, so finding 2 matters.
6. **GAP (unfair to the closure): V unbounded below.** F04 allows any negative V, so steep negative potentials with w > 1 in the collapse are in the class. There the integral diverges like a power of the cut, not a logarithm. STO says such a potential is excluded by the dominant energy condition, which Kaloper and Padilla assume (theory.md, H8 limits). F04 does not impose it. A "history" or a "no cut-free condition" resting on such a V would not count against or for STO's version.
7. **GAP (narrow match).** -1 <= w <= -0.9 excludes all three DESI+CMB+SNe w0 central values (-0.84, -0.67, -0.75; 1.1, 2.6 and 2.6 sigma above -0.9). STO reads w0 > -1 as the direction the global form needs. F03 proposed matching a full DESI row; F04 does not. The w0wa rows also go below -1 in the past, which the class forbids. So K1 "None" would not mean "no history fits the data". The window is also not Ferreira and Avelino's for 0.5 <= a <= 1: they state none.
8. **WORDING.** "Negligible share" has no number, and "except possibly near the bang" has no bound. "An energy density" for the cut does not say which; a split-independent choice is needed.

No finding on: whole history, no free region, finite 4-volume, no bounce, no coupling, no phantom. These are stated clearly.

## Proposed dated note (add under F04; do not change its text)

> **Note 2026-12-24 (after review; F04 above is unchanged).** Readings used from here on.
> 1. "w of the field" means w of the field together with Lambda: w = (K - U)/(K + U), U = V + Lambda/kappa.
> 2. The cut is on 3 (H^2 + k/a^2)/kappa, the total density including Lambda and V.
> 3. The constant in V cannot restore the closure, since it cancels. In C1 the number that restores it must be named for each history (for example one parameter of V after today), and it is not counted as free of cost.
> 4. K0 is known before B1: "Within limits". A static field with dust and radiation converges; with cuts, R324 gives closed space independently of the cut; a moving free field diverges logarithmically. K0 is not evidence for or against the closure.
> 5. Known earlier: the linear potential has a negative result (Ferreira and Avelino 2015, numerical; R326, conditional).
> 6. A result that needs w > 1 (V unbounded or steeply negative) is marked "violates the dominant energy condition" and is not used for a conclusion about STO.
> 7. "Negligible" means below 1 per cent of the total density for a < 0.5; "near the bang" means above 10^10 times today's density. A history using another reading is marked so. (These two numbers are the reviewer's proposal, chosen after F04.)
> 8. The window -1 <= w <= -0.9 is this project's choice. It leaves out the DESI DR2 w0wa central values. "None" at K1 means none in this window and class, not that no history fits the data.

**Weakest step overall.** The match window and the K0 gate: the first can turn K1 into a statement about a LambdaCDM-like history only, and the second was settled before it was asked.
