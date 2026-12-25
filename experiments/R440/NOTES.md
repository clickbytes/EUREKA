# R440: when does a thorium clock pass Oklo?

2026-12-25. One worker. Reviewed once ([review](review.md)); corrections at the end, not read again. [Plan](PLAN.md), [check](check.py). No new measurement, no simulation, no novelty claim.

## Verdict

In precision, thorium is close: at the 1.1e-13 reproducibility already reported, two points about 12 years apart would reach
the Oklo rate (2.2e-18 /yr, 2 sigma), **if** |K_q| = 1.19e4, the reproducibility holds as a long-term stability of one device,
and nothing else drifts. K_q is not established, so no date can be given. For |K_q| = 1e3 the same precision needs 141 years.
At 1e-15 it needs 0.1 yr (|K_q| about 1e4) to 13 yr (|K_q| = 100).

## Formula

Model: d ln X_q/dt = d ln(v/Lambda)/dt = r, alpha and Yukawas fixed. Comparison f_Th/f_ref: slope = (K_q - K_ref) r.

- Optical electronic reference: f/Lambda goes as m_e/Lambda, so K_ref = 1 and K_eff = |K_q - 1| (= |K_q| + 1 for negative K_q).
  The plan's "K_ref about 0" holds for X_q at fixed m_e only; here m_e also follows v. It matters only for small K_q.
- Cs hyperfine reference: K_ref = 0.952 + 0.002 = 0.954 (nearly the same).
- n equally spaced points over T, each with independent fractional uncertainty sigma:
  sigma_slope = (sigma/T) sqrt(12 (n-1) / (n (n+1))). For n = 2 this is sqrt(2) sigma/T.
  Large n gains as 1/sqrt(n), for white noise only. A systematic floor does not average down.
- 2 sigma limit on r (central value zero): |r| < 2 sigma_slope / K_eff. For two points T = 2 sqrt(2) sigma / (r K_eff).
  At 1 sigma, halve every T.

sigma is the long-term reproducibility of the ratio, not the absolute accuracy. T cannot be shorter than the averaging
time needed to reach sigma (1e-18 at 1e-15/sqrt(tau/s) takes about 12 days).

## Required time T (years; two points, 2 sigma)

| abs(K_q) | sigma | (a) 1.04e-16 | r = 1e-17 | r = 4e-18 | (b) 2.2e-18 |
|---|---|---|---|---|---|
| 1.5e5 | 1e-12 | 0.18 | 1.9 | 4.7 | 8.6 |
| 1.5e5 | 1.1e-13 | 0.02 | 0.21 | 0.52 | 0.94 |
| 1.5e5 | 1e-15 or better | < 0.01 | < 0.01 | < 0.01 | < 0.01 |
| 1.19e4 | 1e-12 | 2.3 | 24 | 59 | 108 |
| 1.19e4 | 1.1e-13 | 0.25 | 2.6 | 6.5 | 12 |
| 1.19e4 | 1e-15 | 0.002 | 0.024 | 0.059 | 0.11 |
| 1.19e4 | 1e-18, 1e-19 | averaging time | | | |
| 1e3 | 1e-12 | 27 | 283 | 706 | 1280 |
| 1e3 | 1.1e-13 | 3.0 | 31 | 78 | 141 |
| 1e3 | 1e-15 | 0.03 | 0.28 | 0.71 | 1.3 |
| 1e2 | 1e-12 | 269 | 2800 | 7000 | 12700 |
| 1e2 | 1.1e-13 | 30 | 308 | 770 | 1400 |
| 1e2 | 1e-15 | 0.27 | 2.8 | 7.0 | 13 |
| 1e2 | 1e-18 | averaging time | | | 0.013 |

To pass 2.2e-18 within 10 yr, the smallest usable abs(K_q) is 1.4e4 at sigma = 1.1e-13 and 129 at sigma = 1e-15.

## Precision: reported and projected

| Level | What it is | Source |
|---|---|---|
| 1e-12 | absolute frequency 2020407384335(2) kHz, 2024 | 2406.18719 |
| 1.4e-13 (preprint 280 Hz, two crystals, four months); 1.1e-13 (journal, 220 Hz, seven months) | reproducibility, solid state | 2507.01180; Nature 650 (2026), search summary |
| (2 +- 4)e-14 per day, Th/Yb+, about 23 h | only printed slope seen | 2606.04997 |
| 1e-15 to 1e-16 /sqrt(tau/s) | prospective solid-state instability, not reached | 2606.04997 |
| 1.5e-19 | projected accuracy, single trapped Th3+ ion; never built | 1110.2490 |
| 1e-18 in two weeks | projected statistics, Th3+ | 1110.2490 |

Illustrations from data in hand, **not limits**: the 23 h slope gives about 3e-15 /yr (2 sigma, K = 1.19e4; R436 quotes the
1 sigma 1.5e-15). Treating 1.1e-13 over 7 months as two drift points would give 4.5e-17 /yr, below the atomic limit. That
number is a crystal-to-crystal agreement, not a drift fit; no such limit is published. 2511.13017 reports "no systematic
drift" against 87Sr over nearly a year, without a number for constants.

### Solid-state systematics (quantified in primary sources)

- Temperature: about 0.4 kHz/K on one line; 1e-18 needs 5 microkelvin (2409.11590).
- Line b has zero first-order shift at 195(5) K; a second line can monitor the temperature, and the authors say the shift
  "could" be suppressed below 1e-18 (2507.01180). Not demonstrated.
- Linewidth about 30 kHz against a natural width of millihertz; it depends on Th doping (2507.01180, 2511.13017).
- At 293 K, over one year and three crystals, the standard error is 2 kHz (1e-12), partly without temperature
  stabilisation (2507.01180).
- For a trapped ion, a trap-induced ac Zeeman shift may exceed the 1.5e-19 budget by orders of magnitude unless
  suppressed (Beloy, 2303.04789, search summary).

## K_q

| Value | Source | Status |
|---|---|---|
| -1.19e4 (13%) | 2112.13195, K_q = 1.45 (K_alpha - 1) | constant-density ansatz, old K_alpha; u, d only |
| 1.5e5 | task's older case; 1e4 to 1e5 is the range in 2606.26600 | upper case; I did not trace 1.5e5 to a primary paper |
| about 4.2e4 (u,d), -10 times that for m_s | Flambaum, physics/0604188 eq. (9), rescaled from 3.5 to 8.36 eV | rough model; my rescaling |
| 1e3, 1e2 | "not established" cases | 2611.21807 (via R436) cannot determine even K_alpha |

Strange quark: if v moves all quark masses, X_s moves too. In the Flambaum 2006 estimate the strange term is nine times
the u,d sum with the opposite sign (net -3.8e5). The thorium K and the Oklo limit must use the same quark set; R438 handles
Oklo. Nothing here fixes the strange term for either.

## The alpha term

In the model alpha is fixed. In data the slope is K_q r + K_alpha (dln alpha/dt). The measured 2.4(2.7)e-19 /yr
(2609.26775) gives abs(alpha drift) < 7.8e-19 (2 sigma). With K_alpha = 5900 it feeds into r at most:

| abs(K_q) | leakage into r, per year |
|---|---|
| 1.19e4 | 3.9e-19 (18% of 2.2e-18) |
| 1e3 | 4.6e-18 (above Oklo) |
| 1e2 | 4.6e-17 (below the atomic limit, far above Oklo) |

So alpha is constrained well enough for (b) only if abs(K_q/K_alpha) > 0.35, and for (a) down to abs(K_q) of order 100.
The table of T ignores this term. K_alpha is itself uncertain (5900(2300), sign flipped from -8200).

## Atomic clocks and Oklo

What enters 1.04e-16: the Yb+ E3/Cs drift -3.1(3.4)e-17 /yr (2010.06620, Table II). Cs hyperfine goes as
alpha^2 (m_e/m_p) g_Cs relative to an optical line. With v moving, d ln(m_e/m_p) = 0.952 r, and g_Cs adds 0.002 r
(1205.4235, Table I). So K_eff = 0.954, carried almost wholly by m_e/m_p, not by X_q in the Cs g factor.

- To pass Oklo the ratio drift must be known to 1 sigma of 1.05e-18 /yr: **32 times better than now**.
- Two-point reach with a Cs-limited sigma of 1e-16 (my assumed figure): 135 years. So not close. Regular data at constant
  noise improve as T^(-3/2), which helps but I did not model the real series.
- Optical/optical ratios (Sr, Yb, Al+, Yb+, highly charged ions) reach 1e-18 but have essentially no sensitivity to r.
  Highly charged ions enhance K_alpha, not K_q. A hypothetical optical-grade clock with K = 1 at 1e-18 would need 1.3 yr.
- Molecular vibrational clocks: f goes as sqrt(m_e/M), K_eff about 0.48. At 1e-18: 2.7 yr. Today the Sr2 clock has 4.6e-14
  systematic uncertainty (2209.10864, search summary), which would need about 2600 yr even for (a). A molecular-ion
  projection below 1e-17 exists (1611.03080, search summary).
- Nuclear clock: large K_q, so modest precision suffices, but K_q is the unknown.

## What can be said today

A 229Th nuclear clock is a leading candidate for the first present-day test of a v/Lambda_QCD drift at the Oklo level:
for the published K_q near 1.2e4, long-term stability near 1e-13 over about a decade, or 1e-15 over a few months, would
be enough. This is conditional on K_q (not established, possibly much smaller or with a cancelling strange term), on a
stability that has not been shown over such times, and on alpha being separated (fine for large K_q). It should not be
called "the sharpest coming test" without those conditions. A molecular clock at 1e-18 would get there with a much
better-understood coefficient, but is further from that precision.

## Sources

"Part" = passages read in a pdftotext copy. None was read in full.

| Source | Read |
|---|---|
| arXiv:2112.13195 Fadeev, Berengut, Flambaum | part |
| arXiv:physics/0604188 Flambaum | part (nearly all text; not equation by equation) |
| arXiv:2406.18719 Zhang et al. | part |
| arXiv:2409.11590 temperature sensitivity | part |
| arXiv:2507.01180 reproducibility preprint | part |
| Nature 650 (2026) Ooi et al. | search summary only (the PDF would not download) |
| arXiv:2606.04997, 2511.13017, 1110.2490 | part |
| arXiv:2010.06620, 1205.4235 | part (R436 copies and notes) |
| arXiv:2609.26775, 2606.26600, 2611.21807, 2407.17300 | via R436 notes, not reopened |
| arXiv:2303.04789, 2209.10864, 1611.03080 | search summary only |
| arXiv:2606.08870, 2012.09304 | keyword search only; no drift limit on constants taken from them |

## Not checked

The origin of the 1.5e5 value. Any strange-quark coefficient newer than 2006. The sign or size of K_q from the revised
K_alpha. Correlated or flicker noise. The real span and sampling of the atomic data. Cs fountain accuracy (assumed).
Journal versions. Whether R438's final range changes r (the table gives 4e-18 and 1e-17 for that).

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) confirmed the formula, the table and the α arithmetic. Accepted changes; no table number moves:

1. **Source of 1.5 × 10⁵.** It is Flambaum and Wiringa, arXiv:0807.4943 (abstract and eq. 7), for the u and d quarks only.
2. **Caesium.** The sensitivity of the Cs hyperfine frequency relative to Λ is 1.954; 0.954 is the sensitivity of Cs measured against an optical line. The text had given 0.954 as the first.
3. **Strange term.** In the rescaled 2006 estimate it is ten times the u, d sum, and the net is −9 times, not nine and −8. That estimate rests on the σ-meson model which [R438](../R438/NOTES.md) finds unsupported by later work.
4. **Range.** The times in the table use the nominal Oklo rate. At the strict end of R438's range they are about 40 times longer.
