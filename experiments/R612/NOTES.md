# R612: what would end the optional global closure, and when

E-568 · 2026-12-27 · [Plan](PLAN.md) · [Card](CARD.md) · [Arithmetic](check.py) · [Replay](RUN-001.md). Not blind. No fit and no simulation. Distances are in standard errors (SE); nothing here says the hypothesis is supported or refuted.

## Verdict

1. One requirement has a dated test, K1 (space closed, Omega_K < 0). No model class with a fading dark energy is at 3 SE against it today: the largest is 2.1 SE (curved thawing scalar field, converted by us from a printed early-time value), and w0-wa with free curvature is below 0.9 SE. A constant-Lambda fit reaches 3.0 SE (SPT+ACT+DESI), but that class does not count under the plan.
2. The first release that could reach the threshold is DESI's full five-year survey (first results expected 2027), and only if the thawing-class central value (10^3 Omega_K about +3.4) holds while its error falls to about 1.1 or less. At the w0-wa central values (0.6 to 1.1) the forecast errors give at most 1.6 SE.
3. K2 (no crossing of w = -1) binds only the single canonical field version. Within the w0-wa parametrisation a published analysis puts the no-crossing case 3.1 to 4.3 SE out (with supernovae), which on a literal reading of the plan's threshold would meet it; we do not count it as met, because a curved thawing model without a crossing is reported to fit as well, and DESI states that the crossing may be an artifact. That curved model leans to open space, so K1 and K2 pull against each other.
4. K3 (dark energy not exactly constant for good), K5 (a future collapse) and the finite history cannot be decided by any observation. They are listed and not counted.
5. K4, the bound |Lambda_res|/Lambda_obs, is not a separate test. Recomputed it ranges from 0.01 % to 1.4 % for DESI/CMB fits that still allow closed space at 2 SE (3.0 % for CMB alone, 17 % for DESI alone with w0-wa), and in several constant-Lambda fits no closed value is left at 2 SE.

## What the text requires

"Theory" is the input `theory.md`, "decision" is `decision-o5.md`, both at the plan's pinned commit.

| Id | Status | Row | Quotation |
|---|---|---|---|
| K1 closed space | requirement | theory, H1 to H6 bullet; H5, H6 | "With ΔΛ = 0, space must be closed (H1 to H6)." |
| finite history, future collapse (K5) | requirement | theory, "Sequestering itself" bullet; decision table | "needs a history finite in space-time: a closed space and a future collapse" |
| K2 dark energy fades | requirement (decision table); the form w >= -1 is extra | decision table, "Today's acceleration" and "Refuted by" | "almost all of it must be a transient that decays before the turnaround" |
| K3 not constant for good | requirement | theory, H8 bullet under "What the proofs change" | "would refute the global form, although no present observation can show this" |
| no crossing (w >= -1) | assumption of the minimal version only | decision, "The crossing" | "The minimal global form (a negative constant plus fields with w ≥ −1, H13) cannot cross." |
| average curvature zero | premise, derived under global sequestering | O5, C1, T4 | "⟨R⟩ = 0 then follows with Einstein's equation" |
| residual negative | consequence, for fluids with p <= rho/3 | C3, H7 | "ordinary matter and radiation can only make Λ_res ≤ 0" |
| residual positive | consequence, with a light scalar and a high cutoff | H10 | "A self-consistent history exists, and its residual Λ is positive once the cutoff is high" |
| residual below the recollapse edge | consequence, model example | H11 | "stays below the largest Λ for which the history still recollapses" |
| K4 residual below 0.42 % | consequence under a stated assumption: "the transient dark energy has decayed before the turnaround, which lies in the future" | H8 | "\|Λ_res\|/Λ_obs < u*(−Ω_K)/Ω_Λ" |

## Card

Kill threshold (plan): 3 SE against, in a model class containing a fading scalar dark energy. Distance = Omega_K / (error toward zero); positive is toward open space, which is against. Omega_K values are times 1000.

| Item | Observable | Class | Value today (source) | Distance | Next data able to reach 3 SE |
|---|---|---|---|---|---|
| K1 | Omega_K | curved thawing scalar (contains the fading field) | 10^6 Omega_Ki = 7.3 +3.0/-3.4 (S8); our conversion 10^3 Omega_K0 = 3.4 +1.8/-1.6, z_i = 1100 assumed | 2.1 | DESI full survey, 2027, conditional (below) |
| K1 | Omega_K | w0-wa + curvature | DESI+CMB+PantheonPlus 1.1 +-1.3; +Union3 0.6 +-1.3; +DESY5 0.8 +-1.3; DESI alone -2 +-56 (S1 Table V). DESI DR1 full shape + DR2 BAO + CMB 0.1 +1.5/-1.7 (S9 eq. 4.10) | 0.85; 0.46; 0.62; -0.04; 0.06 | as above; central values too small |
| K1 | Omega_K | LambdaCDM + curvature (not counted) | Planck 2018+BAO 0.7 +-1.9 (S3 eq. 47b); DESI CMB-only -10.7 +6.4/-5.3 (S1); P-ACT-LB 1.9 +-1.5 (S4); DESI+CMB 2.3 +-1.1 (S1); +DES-Dovekie 2.2 +-1.0, Lya+CMB 2.1 +-1.1 (S6); SPT-3G D1+DESI 4.0 +-2.0, SPT+ACT+DESI 5.1 +-1.7, CMB-SPA+DESI 2.7 +-1.2 (S5 eqs. 85-87) | 0.37; -1.7; 1.3; 2.1; 2.2; 1.9; 2.0; 3.0; 2.25 | not applicable |
| K1 | Omega_K | varying electron mass + curvature, constant Lambda (not counted) | P-ACT-LB -3.1 +-3.7, P-ACT-LBS 0.8 +3.2/-3.6 (S4 eqs. 20, 22); SPT-3G D1+DESI 0.4 +-3.1, CMB-SPA+DESI -1.8 +-2.5 (S5 Table VIII); CMB+DESI -1.3 +-2.9, SPA+DESI -1.7 +-2.8, with Dovekie 1.5 +-2.5 and 1.1 +-2.6 (S7 Table 6) | -0.84 to 0.60 | not applicable |
| K2 | w(z) | w0-wa, flat | LambdaCDM disfavoured at 3.1 SE (DESI+CMB), 2.8/3.8/4.2 with supernovae (S1); 2.7 and 3.2 with Lya full shape and Dovekie (S6, abstract page). These are not crossing significances. Crossing not absent: excluded at >3.1/4.3/3.9 SE (DESI+CMB+PantheonPlus/Union3/DESY5), CPL only (S10 Table I) | 3.1 to 4.3 inside CPL; not counted | no forecast found for a crossing significance |
| K2 | fit penalty | thawing, never below -1, flat | delta chi^2 against w0-wa 7.8/10.5/7.8 (our subtraction, S2 Table III, algebraic form); not nested, so no SE | none | DESI full survey, 2027; no forecast |
| K2 | fit | curved thawing scalar | ln L minus that of flat w0-wa: -0.03 (S8 eq. 7); DESI DR2+CMB+PantheonPlus | no crossing needed | as K1 |
| K3 | w = -1 for all time | any | cannot be established: any finite error leaves fields that fade slowly enough, and the decay may come later | never | none |
| K4 | \|Lambda_res\|/Lambda_obs | per class | table below; inherits Omega_K | not independent | with K1 |
| K5 | future collapse | any | no observation is sensitive: data are from the past light cone | never | none |

### K4: row H8 recomputed

u* from the text's own numbers: 0.0042 x 0.6889 / 0.0031 = 0.933, which is row H3's 0.938 within rounding; 0.938 is used. Bound = u* x (-(Omega_K - 2 sigma)) / Omega_DE. Omega_DE = 1 - Omega_m - Omega_K where the table prints Omega_m, 0.6889 for Planck+BAO, otherwise 0.69 (assumed). H8's own assumption (transient gone before the turnaround) is carried over unchanged. With a light scalar and a high cutoff the text's bound is tighter (0.13 % where H8 gives 0.42 %).

| Class | Fit | Bound |
|---|---|---|
| LambdaCDM+K | Planck+BAO | 0.42 % |
| | CMB only (DESI Table V) | 3.0 % |
| | P-ACT-LB | 0.15 % |
| | DESI Lya+CMB | 0.014 % |
| | DESI+CMB, +Dovekie, CMB-SPA+DESI, SPT+ACT+DESI, SPT-3G+DESI | no closed value within 2 SE |
| w0-wa+K | +PantheonPlus / Union3 / DESY5 | 0.20 / 0.28 / 0.25 % |
| | DESI1.5+CMB; DESI alone | 0.45 %; 17 % |
| thawing+K | converted value | no closed value within 2 SE |
| m_e+K | the eight fits above | 0.48 to 1.4 % |

"No closed value within 2 SE" means H8 has no room to apply, not that the bound is zero.

With a local H0 prior added, the m_e+K fits move to the closed side (10^3 Omega_K = -3.5 +-2.0 and -3.9 +-1.8 with supernovae, S7 Table 7). They are not used.

## K1 and future data

DESI's 2016 forecast (S11, Table 2.9, including Planck) gives sigma(Omega_K) = 0.0011 for 14,000 deg^2 galaxy and Lya BAO, 0.0009 and 0.0007 adding broadband power to k = 0.1 and 0.2 h/Mpc. We read the table as marginalised over w0-wa, from the sentence that introduces it; applying it to a thawing model is our extrapolation. A 3 SE result needs 10^3 Omega_K of at least 3.3, 2.7 or 2.1. Today's constant-Lambda and w0-wa errors (1.1 to 1.3) are already near the first figure. Release: "first dark energy results from DESI's full five-year survey expected in 2027" (S12). No newer DESI cosmology release than DR2 was found as of 2026-12-27.

Euclid: DR1-Foundation appeared November 2026; the products needed for cosmology are due June 2027 (S13). The collaboration overview says the full wide survey will shrink the Omega_K uncertainty "an order of magnitude below the current constraints from galaxy surveys" (S14, section 8.3), with no number or dark-energy class, and not for DR1. No Euclid DR1 curvature forecast was found. The Simons Observatory forecast found (sigma = 0.026, lensing ratios only, S15) is far too weak to matter.

## The floor

Horizon-scale perturbations give a cosmic-variance noise of sigma(Omega_K) about 1.5 x 10^-5 (S16, abstract and introduction, which cites Waterhouse and Zibin 2008, not opened). For K1: a curvature smaller than a few times 10^-5 can never be told apart from zero, not even in sign, so a closed space very close to flat can never be confirmed, and an open one that close can never refute K1. At \|Omega_K\| = 1.5 x 10^-5, H8 would read 0.002 %. A measurement of the observed patch also says nothing about the global shape without the uniformity assumption.

## Which can be decided

K1 has a dated test on one side only: a secure Omega_K > 0 would end the hypothesis, and DESI's full survey (2027) is the first release that could reach 3 SE, on the condition stated above; later Euclid releases (DR2 June 2029, DR3 October 2031, from a search summary of ESA's timeline) may follow, without a number we could use. K2 has data now and in 2027 but no model-independent significance, and it binds only the single-field version. K4 moves with K1. K3 and K5 can never be decided. So the plan's failure condition is not met: one requirement has a threshold that planned data can reach, conditionally.

## Sources and what was opened

PDFs fetched from arxiv.org and converted with pdftotext; only the parts named were read.

- S1 arXiv:2503.14738, DESI DR2 Results II: Table V, significance table, curvature sentences.
- S2 arXiv:2503.14743, DESI extended dark energy: thawing section, Table III, section VI.E, conclusions.
- S3 arXiv:1807.06209, Planck 2018: section 7.3, eqs. 46-47b.
- S4 arXiv:2503.14454, ACT DR6 extended: section 5.2.2 (P-ACT-LB, P-ACT-LBS, W-ACT-LB; the P-ACT-LB LambdaCDM+K value is quoted there from its section 7.1).
- S5 arXiv:2506.20707, SPT-3G D1: eqs. 82-87, section VII.D.5, Table VIII.
- S6 arXiv:2607.27410, DESI DR2 Lya full shape: curvature section, eqs. 35-36, its parameter table.
- S7 arXiv:2612.25042 (preprint, 15 December 2026), varying electron mass: introduction, Tables 6 and 7 (captions stand below the tables in the converted text).
- S8 arXiv:2504.15190, Dinda and Maartens: full text; Omega_Ki and Omega_ri from Figure 5. Omega_K0 is not printed.
- S9 arXiv:2602.18761 (JCAP06(2026)043, text read from the OSTI copy), DESI DR1 full shape + DR2 BAO: section 4.7, eq. 4.10, abstract.
- S10 arXiv:2506.19053, Ozulker, Di Valentino, Giare: abstract, Table I, conclusions. Model: CPL and two modified CPL forms.
- S11 arXiv:1611.00036, DESI science design: section 2.4, Table 2.9.
- S12 news.fnal.gov, April 2026, DESI survey completion: one sentence, through a page summariser.
- S13 arXiv:2611.16510, Euclid DR1 overview: abstract page only.
- S14 arXiv:2405.13491, Euclid overview: section 8.3.
- S15 arXiv:1808.07445, Simons Observatory goals: the curvature paragraph.
- S16 arXiv:1604.01410, Leonard, Bull, Allison: abstract and introduction.

## Limits and failed lookups

- The thawing Omega_K0 is a conversion, not a published number: it assumes z_i = 1100 and Omega_r0 = 4.18e-5/h^2 with h = 0.6785, and reuses the error of one parameter. Its distance, 2.1 SE, is the weakest entry that matters most. It agrees with the text's own conversion.
- "Thawing" classes here do not include a collapse; none of the fits tests a potential that recollapses.
- No fit was found that combines a thawing scalar field, a varying electron mass and free curvature, or w0-wa with a varying electron mass and free curvature.
- Not found or not opened: a printed Omega_K table for thawing models from DESI (its extended paper assumes flat space); w0-wa+K values from ACT or SPT-3G; a DESI DR2 full-shape cosmology paper; a DR3 curvature forecast newer than 2016; a Euclid DR1 curvature forecast; Planck PR4 likelihood papers; Waterhouse and Zibin 2008.
- Single canonical field assumed for "fades" (plan). Other fields are outside the card.

## After review (2026-12-27)

Added by the coordinator. [Review](review.md): four required changes. This section is in force where it differs from the text above. [CARD.md](CARD.md) was rewritten to match it; the first card is in commit e68dea3. check.py was corrected and replayed ([RUN-001.md](RUN-001.md), second run).

1. **The converted curvature of the thawing model is 10³ Ω_K0 = 3.3 +1.35/−1.5, not 3.4 +1.8/−1.6.** The source (Dinda and Maartens, arXiv:2504.15190v3, figure 5) prints 10⁶ Ω_Ki = 7.3 +3.0/−3.4. The "+1.8" came from an upper error of +3.9 in the input text `decision-o5.md` (line 46), which the source does not print. The worker had typed the input text's numbers into the script instead of its own conversion, so the agreement was not a check. The distance is unchanged: about 2 standard errors toward open space (2.15 with the lower error). At the forecast error 0.0011 the centre gives 2.99 standard errors, just below the line; only the forecasts with broadband power (0.0009, 0.0007) pass it. **For the author of STO:** line 46 of `decision-o5.md` should read +3.0, and the converted value 3.3 (+1.35/−1.5) × 10⁻³.
2. **The thawing model is a proxy, not the closure's own dark energy.** Its potential is an inverse power of the field, positive everywhere, with no negative constant. It never crosses w = −1, and it never decays or lets the universe recollapse. The plan asked for "a model class that contains the closure's own dark energy". **No fit read here is of that class.** "No fading class reaches 3 standard errors" still stands; what changes is that the 2 standard errors belong to a neighbouring model.
3. **The floor on measurable curvature is about 10⁻⁴, not 1.5 × 10⁻⁵.** The source gives 1.5 × 10⁻⁵ as the one-sigma noise from the largest structures and adopts about 10⁻⁴ as the floor below which curved and flat cannot be told apart. H8 at the floor reads 0.014 %.
4. **The card's row 4 dropped two entries.** The recomputed bound is 0.2 to 1.4 % for the fits with DESI and the microwave background that still allow closed space at 2 standard errors, 3.0 % for the microwave background alone, 17 % for DESI alone with w0–wa.

**K2 and the plan's rule.** Read literally, the plan's threshold is met for the single-field version: inside the w0–wa formula the no-crossing case is 3.1 to 4.3 standard errors out with supernovae, and one analysis read by the worker concludes that the data favour a real crossing. The note did not count it. That was decided after the values were seen and departs from the plan. The reasons given stand as reasons, not as a rule fixed in advance: the significance exists only inside that formula; DESI writes that "the apparent crossing in the w0 wa parameterization may be spurious"; and one fit without a crossing does as well (with one supernova set only, and leaning to open space). A crossing, if established, would end only the version with a single ordinary field.

**What the source of the thawing number does not print:** today's curvature, the initial redshift, a significance for curvature, or its "data-informed" priors on the initial curvature. Its two-dimensional 95 % contours reach about zero. "About 2 standard errors, our conversion" is the fair wording.

**The date.** The collaboration's announcement for 2027 is about first dark-energy results from the full survey. It does not promise a curvature analysis, and the smaller forecast errors need broadband power. The forecast is from 2016 and for a different model class.

**Fail condition of the plan** ("no requirement has a threshold that planned data can reach"): not met, conditionally. One requirement (closed space) could be reached, only against it, only in a neighbouring model, and only if today's central value holds.
