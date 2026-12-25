# R443: what is established about K_q of the 229Th clock transition?

2026-12-25. One literature worker, not yet reviewed. [Plan](PLAN.md), [check](check.py). No simulation, no novelty claim. **Some sentences in the body are superseded: see the reader's note at the end.**
Texts are arXiv PDFs converted with pdftotext; journal versions were not compared. Convention: df/f = K_q dX_q/X_q,
X_q = m_q/Lambda_QCD, m_q = (m_u+m_d)/2.

## Verdict

K_q is **not established**: not its sign, not its order of magnitude. K_alpha is partly constrained by data through a
nuclear shape model. K_q has no data input of its own. Every printed K_q is either (a) a rough nuclear model, or
(b) K_alpha times an assumed coefficient. Printed model values for u,d run from |K_q| = 0.9e4 to 1.5e5. No published
lower bound exists, and some authors argue there is no reason for enhancement at all.

## Table

| Paper | K_alpha | K_q (as printed) | quarks, sign | method and inputs | uncertainty stated | read |
|---|---|---|---|---|---|---|
| Flambaum 2006, physics/0604188 (PRL 97 092502), eqs. 1-9 | 4e5 at 3.5 eV (1.7e5 at 8.36, my rescaling) | 1e5 for X_q, -1e6 for X_s, at 3.5 eV (4.2e4, -4.2e5 rescaled) | u,d,s; q +, s - | Nilsson energies 2C = 8D = -1.4 MeV; Walecka model; D taken proportional to alpha | none | full |
| Hayes, Friar 2007, nucl-th/0702048 | no enhancement expected | not given; "no obvious reasons" to expect any | - | Feynman-Hellmann; Nilsson: dVC = 0, kinetic difference 0 (asymptotic) or -0.49 MeV (full), "zero to a few MeV" | qualitative | full |
| Hayes, Friar, Moller 2008, 0805.2454 | abs <~ 4000 (30 keV; the number is Berengut 2009's reading) | not computable | - | microscopic-macroscopic: identical deformations | 30 keV mesh; strong terms uncontrolled | full |
| Flambaum, Auerbach, Dmitriev 2009, 0807.3218 | ~1e4 (100s of keV) | none | sign of dVC changes with deformation | Coulomb polarisation by Nilsson neutron | "can hardly give a better estimate" | full |
| Flambaum, Wiringa 2009, 0807.4943, eqs. 1-7 | (argues enhancement exists) | 1.5e5 at 7.6 eV (1.36e5 at 8.36) | u,d only; printed + (see below) | spin-orbit E_so = -1.04 MeV, coefficient -0.22; bulk +1.04 MeV, coefficient -1.45, both from light nuclei (A <= 9) | abstract of conclusion: not better than a factor 2 | full |
| Litvinova et al. 2009, 0901.1240 | between -4e4 and +4e4 (abstract); 1e2 to 1e4 (summary) | none: quark dependence of the functional "unknown" | sign uncertain | HF/HFB, SkM*, SIII: dVC +0.45, -0.31, -0.098, +0.001 MeV; neutron kinetic +2.6, +0.95, -0.73, +0.09 MeV | no reliable value | most (a middle part of secs. V not read) |
| Berengut et al. 2009, 0903.1891 | dVC/omega; proposes to measure it | none (cites others) | - | spheroid: dVC = -506 d<r2>/<r2> + 23 dQ0/Q0 MeV | - | full |
| Thielking et al. 2018, 1709.05325 | dVC = -0.29(43) MeV; "most likely" abs ~4e4 | none | not resolved | d<r2> = 0.012(2) fm2, Q0m/Q0 = 0.99(4) | as given | part |
| Safronova et al. 2018, 1806.03525 | (abs 1e4 to 1e5, quoted) | none | - | d<r2> = 0.0105(13) fm2 | 12% on d<r2> | part |
| Fadeev et al. 2020, 2007.00408 | -0.82(25)e4 | none | alpha - | constant nuclear density ties Q0 to <r2>; dVC = -0.067(19) MeV | experimental error; ansatz ~25% | full |
| Fadeev et al. 2022, 2112.13195, eqs. 3-5 | -0.82e4 | **-1.19e4** (13%) | u,d; - | K_q = 1.45 (K_alpha - 1) | 13% experiment, ~25% ansatz; nothing for the 1.45 | full |
| Beeks et al. 2024, 2407.17300 | **+5900(2300)** | none | alpha + | measured dQ0/Q0 = 1.791(2)% and d<r2>; constant volume fails | experiment only; 1% change of octupole deformation shifts K by 2850 | main full, supplement nearly |
| Caputo et al. 2024, 2407.17526 (v2) | abs ~1e4 likely; O(1) "unlikely" | none for X_q; alpha_s: K_s = K_s^em + K_s^nuc, K_s^em ~ beta K_em, beta "expected" ~1 | abs only | geometric and halo models | p of order 1 in halo model | main text nearly full, supplement no |
| Minkov, Palffy 2026, 2609.18696 | 1e3 to 1e4 | none | - | Skyrme HFBCS, octupole, tuned pairing | 0.1 keV numerical limit | full (main) |
| Lu, Zhao, Zhou 2026 (review), 2606.26600 | 1e4 to 1e5 | "1e4 - 1e5", K_q ~ dV_N/omega | none | cites 2006 and 2009 | model dependent | part |
| Flambaum, Mansour 2025, 2508.07266, eqs. 28-35 | 0.59(23)e4 | 1.5 K_alpha = 0.89e4 on m_q; -7 K_alpha on Lambda | + | E_S coefficients 7.9 (Lambda), -1.5 (m_q) | "rough estimate" | part |
| Baruch et al. 2026, 2611.21807 | not reliably determined "within this model" | none (no quark content) | - | deformed Fermi; hexadecapole and skin difference unconstrained | K_<r2> = -1.8e4, K_Q = +2.6e4 cancel | part (abstract, secs. 5-6) |

Beeks K_alpha in 1.45 (K_alpha - 1) would give K_q = +8.6e3 (5.2e3 to 1.19e4 within its error). This is arithmetic;
I saw no paper that prints it (2508.07266 prints the close 1.5 K_alpha).

Corrections to the task's list: Hayes-Friar-Moller is 0805.2454 (0805.0745 is a statistics paper). No "1e8" for thorium
was found in 2407.17526; it says order 1e4. The 1e8 of 0807.4943 is the samarium resonance.

## The logical link

f = dE_C + E_S, f = 8.36 eV, E_S = everything non-Coulomb (strong and kinetic, excited minus ground).
K_alpha = dE_C/f. K_q = (E_S/f) k_S, with k_S = dln E_S/dln X_q, so

    K_q = k_S (1 - K_alpha).

Fadeev, Berengut, Flambaum set k_S = -1.45. That is the average dependence of the **total binding energy** of nuclei
with A <= 9 on the light-quark mass (0807.4943 Table I, -1.08 to -1.93). The assumption linking K_q to K_alpha is that
the small **difference** E_S between two states of A = 229 has that same logarithmic derivative.

This does not follow. E_S is a sum of pieces, E_S = sum E_i, each with its own k_i:

    K_q = sum(k_i E_i) / f,     sum E_i = f - dE_C.

The measurement constrains only the sum of E_i (through dE_C). If two pieces of MeV size with k differing by order one
cancel in part, K_q is of order 1e5 even if dE_C = 0; they can also cancel in sum(k_i E_i) with dE_C large. So
**K_alpha neither bounds K_q from above or below nor fixes its sign.** Flambaum-Wiringa is an example of the split: its
spin-orbit (-0.22) and bulk (-1.45) pieces give 1.3e5 x 1.23 from about 1 MeV each. The limiting quantity is the
unmeasurable split of E_S and the k_i of each piece, not dE_C.

## Two points on printed formulas (my observations, not published errata)

1. **0807.4943 sign.** Its inputs (E_so = -1.04 MeV, E_b = +1.04, coefficients -0.22 and -1.45) give
   d omega = -1.28 MeV dX_q/X_q. Eqs. (2), (6), (7) print a positive result (+1.2 MeV, +1.5e5). The magnitude agrees;
   the sign conflicts with the paper's own inputs (checked on the page image). The journal version was not checked.
2. **2508.07266 Lambda coefficient.** With alpha fixed, an energy depending on Lambda and m_q alone obeys
   dln E/dln Lambda + dln E/dln m_q = 1. Its eq. (30), 7.9 and -1.5, sums to 6.4. Unless other quark masses carry -5.4
   (the paper neglects the strange quark), the -7 K_alpha on Lambda should not be used. In the X_q convention
   (-1.45) the Lambda coefficient of E_S is +2.45.

## Strange quark

Only the 2006 paper prints a thorium strange coefficient (-10 times the u,d sum, opposite sign; net -9). It rests on the
singlet sigma meson coupling that [R438](../R438/NOTES.md) finds unsupported by later work. 0807.4943 excludes it,
2112.13195 does not mention it, 2508.07266 neglects it. I found no 2025-2026 K_q with a strange quark, and no lattice or
chiral-EFT derivation for thorium (two searches; not proof of absence).

## Established and estimated

Established (measured):
- f = 8.3557335540 eV (2.020407384335(2) PHz).
- d<r2> = 0.0105(13) fm2 (isomer shift plus atomic theory); dQ0/Q0 = 1.791(2)%.

Model-dependent:
- dE_C. Spheroid gives +0.049(19) MeV (Beeks), constant density -0.067(19) MeV (Fadeev 2020), so data fix neither the
  value nor the sign without a shape model. Octupole, hexadecapole and skin differences are unconstrained. There is
  no model-independent "within X" bound. Typical model size: tens to hundreds of keV.
- K_alpha: order 1e4 is favoured by several models; cancellation to much smaller values is not excluded.

Not known: sign and magnitude of K_q, for u,d alone and more so with s.

Range of |K_q| in print (explicit numbers, u,d): **0.9e4 to 1.5e5**. With the strange quark: up to about 4e5
(rescaled 2006 model). Qualitative dissent: no enhancement expected (Hayes-Friar). So 0.9e4 is the smallest printed
number, not a lower bound.

## What would establish K_q

Measuring df/f, K_alpha or more multipole moments cannot: none changes X_q by a known amount. Routes:
1. A nuclear calculation that predicts f and its derivative with respect to quark masses (ab initio or calibrated
   density functional with quark-mass-dependent couplings), validated on the measured d<r2>, dQ0, moments. Required
   accuracy: derivative of a difference of MeV pieces; present models miss f by keV or more.
2. A second observable with known independent dependence: two clocks or transitions seeing the same (dX_q, dalpha)
   signal, one with computable K_q. This needs a nonzero signal, so it cannot be done now. A detected variation would
   then measure K_q/K_alpha times dX_q/dalpha, not K_q alone.
3. A proxy: measured isotope or isomer systematics of the same orbital pair under a changed nuclear environment would
   test the model, not measure K_q. I saw no published proposal of this kind.

## Consequence for the repository

"K_q = -1.19e4, not established" is right. Add: it is K_alpha times an assumed 1.45, with the old K_alpha; the newer
K_alpha flips its sign. Quote sign as unknown.

T = 2 sqrt(2) sigma/(r |K_q|), sigma = 1.1e-13, r = 2.2e-18 /yr (two points, 2 sigma):

| abs(K_q) | source | T, years |
|---|---|---|
| 1.5e5 | 0807.4943, largest u,d | 0.94 |
| 1.36e5 | same, rescaled to 8.36 eV | 1.04 |
| 1.19e4 | 2112.13195 | 12 |
| 0.89e4 | 2508.07266, smallest printed | 16 |
| 1e3 | hypothetical | 141 |
| O(1) | no enhancement | 1.4e5 |

"About a decade to pass Oklo" is the middle case. Over the printed range it is **1 to 16 years**; with no lower bound on
|K_q| there is no upper bound on T. R440's other conditions (long-term stability, nominal Oklo rate, alpha term) still
apply.

## Not read

- He and Ren (2007, 2008): only through citations (0807.4943 gives their 0.7e5 rescaled).
- Thielking, Safronova: relevant passages only. Baruch: abstract and sections 5-6, plus part of 4. Lu et al.,
  Flambaum-Mansour: relevant sections. Caputo supplement. Journal versions of all (in particular the published Beeks
  paper, Nat. Commun. 16, 9147, as cited by Minkov and Palffy, and PRC 79 064303 for Litvinova).
- 2608.08133 (highly charged Th): keyword search only; it quotes K_q ~ K_alpha ~ 1e4 from others.

## Coordinator's note (2026-12-25)

Not reviewed. The two remarks on printed formulas (a sign in arXiv:0807.4943 and a sum in arXiv:2508.07266) are this worker's observations from the arXiv versions. They are not established errors and must not be quoted as such before a second reader and the journal versions confirm them.

## Corrections after review (coordinator, 2026-12-25)

The [review](../R451/review.md) opened the papers and confirmed the central points: K_q = 1.45 (K_α − 1) is eqs. 2 to 5 of arXiv:2112.13195, the Beeks K_α is positive, and the timing range is right. Accepted changes:

1. **arXiv:2508.07266 does include the strange quark** (it sets dm_s/m_s = dm_q/m_q). So 0.89 × 10⁴ is not a u, d number. The printed range reads: for u and d only, 1.19 × 10⁴ to 1.5 × 10⁵; with the strange quark included in one paper, 0.9 × 10⁴.
2. **The sum in arXiv:2508.07266.** Confirmed as a real inconsistency of that method (it keeps only the nucleon and pion derivatives). Wording to use: "this hadron-mass method does not give a consistent Λ dependence; we would not use its −7 K_α". The explanation by the strange quark is withdrawn.
3. **The sign in arXiv:0807.4943.** Confirmed in the arXiv text (v1 and v2): the printed inputs give −1.28 MeV, the paper prints +1.2 MeV. Wording to use: "we read this as a dropped sign; the size is unaffected; journal version and errata not checked".
4. "No published lower bound" means: none found in the papers read. "The newer K_α flips the sign" means: it would, under the same assumption. The relation also assumes that the Coulomb energy does not depend on quark masses.

This replaces the coordinator's note above: the two remarks are now confirmed by a second reader against the arXiv versions, not against the journals.

## Reader's note from the ledger (coordinator, 2026-12-25)

The body gives the printed u, d range as 0.9 × 10⁴ to 1.5 × 10⁵. The u, d range is 1.19 × 10⁴ to 1.5 × 10⁵; 0.9 × 10⁴ includes the strange quark (corrections above). See [the ledger](../R453/NOTES.md) for the values in force.
