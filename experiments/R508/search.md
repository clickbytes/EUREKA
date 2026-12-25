# R508 prior-use search (2026-12-25)

## Verdict

No paper found that applies the quark-mass dependence of arXiv:2610.23332 / 2611.07864 to standard-model BBN,
a varying Higgs vev, varying quark masses or a fine-tuning bound. No paper found that states a vev or quark-mass
bound combining a deuteron response of -0.8 to -1.7 taken from these lattice data with Yp = 0.2458 +/- 0.0013.
Subjective probability that the application is new (not public as of today): about 0.92.
The novelty is narrow: each separate ingredient has been used (see below), so the claim must be worded as
"first use of this lattice response", not "first bound with the new helium" or "first use of a response near -0.8".

## What was searched

arXiv API (export.arxiv.org/api/query, sorted by date):

- `abs:nucleosynthesis AND abs:"quark mass" AND submittedDate:[202501010000 TO 202612312359]` (3 hits: 2610.39579, 2508.07266, 2502.15409)
- `abs:nucleosynthesis AND abs:"Higgs" AND abs:"vacuum" AND submittedDate:[2025..2026]` (6; relevant: 2609.18168)
- `abs:deuteron AND abs:"quark mass" AND submittedDate:[202609010000 TO 202612312359]` (1: 2611.07864)
- `abs:"pion mass" AND abs:nucleosynthesis`, 2025-2026 (0)
- `abs:nucleosynthesis AND (abs:"fundamental constants" OR abs:"electroweak scale" OR abs:"weak scale")`, 2025-2026 (6; 2609.13140, rest unrelated)
- `abs:"Higgs vev"`, 2025-2026 (6; only 2609.18168 is BBN)
- `(abs:"fine-tuning" OR abs:anthropic) AND abs:deuteron`, 2025-2026 (3, unrelated)
- `(abs:"big bang nucleosynthesis" OR abs:BBN) AND (abs:deuteron OR abs:"binding energy" OR abs:"quark masses" OR abs:Higgs)`, since 2026-10-15 (5; 2610.39579, 2611.15852)
- `(abs:"light quark mass" OR abs:"quark masses") AND (abs:"early Universe" OR abs:primordial OR abs:cosmological)`, since 2026-10-15 (1: 2610.39579)
- `(abs:"weak scale" OR abs:"Higgs vacuum expectation value") AND (abs:helium OR abs:deuterium OR abs:nucleosynthesis)`, 2025-2026 (3; 2609.18168)

INSPIRE citation listings, `q=refersto:recid:N` (recid from /api/arxiv/ID). Syntax check: for 2402.08626
(recid 2757987) it returns 18 papers including 2611.07864 and 2610.23332, which do cite it in their reference lists.

- 2611.07864: 4 citers, none BBN
- 2610.23332: 6 citers: 2611.15852 and 2611.07195 (nuclear atomic dark matter), rest lattice
- 2601.22238: 43 citers; 2601.22239: 40; only 2610.39579 and 2609.13140 touch varying constants
- 2402.08626: 18; 2403.09325: 14; 2502.15409: 2; 2609.18168: 0; 2610.39579: 1
- 2401.15054: 143 (first 60 listed, nothing relevant)

Some INSPIRE free-keyword queries returned 0 or almost nothing; they are not used as evidence.
WebSearch, three queries: "2026 big bang nucleosynthesis Higgs vacuum expectation value bound deuteron binding energy
quark mass dependence lattice QCD helium Y_p = 0.2458"; "lattice QCD nucleon-nucleon 2026 deuteron unbinds pion mass
implications nucleosynthesis fine-tuning quark mass constraint"; "2026 arXiv constraint on light quark mass variation
at BBN using new LBT helium Aver Y_p 0.2458 Higgs vev delta v/v". Nothing beyond the list above.

PDFs were text-searched (relevant passages only, not read in full).

## Closest papers

- **2611.07864 / 2610.23332 (the lattice papers).** Introductions motivate BBN and cite the constraint literature
  (Bedaque et al., Berengut et al., Hall et al., Burns et al., Meyer-Meissner). No BBN application or bound seen in the
  text search.
- **2610.39579** (29 Oct 2026). Closest on data. Uses Yp = 0.2458 +/- 0.0013 and D/H = 2.508 +/- 0.029; fits
  delta_q = ln(mq_BBN/mq_0) = 0.0056 +/- 0.0041 (Neff model) and 0.0072 +/- 0.0044 (early dark energy), with CMB and BAO.
  Sensitivities come from Berengut et al. 2013 (dlnYp = -0.56, dlnD/H = 3.9 per dln mq, central values), not from new lattice data.
  So a light-quark-mass bound with the new helium already exists and must be cited.
- **2609.18168** (v2, Sep-Oct 2026). Varying Higgs vev with nuclear effects; binding responses from Flambaum-Wiringa 2007
  (K of order -0.8 for the deuteron is that paper's value from memory, not checked here). Helium is Aver et al. 2015,
  0.2449 +/- 0.0040, not the new one. Result v/v0 = 1.0010 +/- 0.0027 (with CMB and BAO).
- **2609.13140** (Sep 2026). Uses LBT helium on varying constants (electron mass, alpha); no quark-mass or vev bound seen.
- **2611.15852** (Nov 2026). Cites 2610.23332 only to say heavy-quark di-nucleons may be unbound; twin-sector BBN uses
  an older deuteron fit (its refs [109, 110]). Not a use of the new response.
- **2403.09325** (Meyer-Meissner), **2402.08626** (Burns et al.), **2503.15162** (review): earlier vev bounds, PDG-era
  helium, predate the lattice data.
- **2502.15409**: strange quark mass only. **2508.07266**: Lambda_QCD variation, not this.

## Limits

Not covered: conference slides and proceedings not on arXiv, theses, journal-only articles, and postings too recent
to be indexed (INSPIRE citation lists lag by days to weeks). The lattice authors and the BBN groups are obvious
candidates to do this soon; recheck before any public statement. Deuteron responses used inside 2610.39579's source,
2403.09325 and 2402.08626 were not extracted numerically.
