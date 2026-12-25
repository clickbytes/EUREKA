# R503: which reverse rate is behind the curves of arXiv:2402.08626?

E-458, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R503/check.py`, ends `PASS R503`), [data](data.json), [driver](bbn.py). Not blind. No new physics claim, no novelty claim. Nothing was sent to anyone.

## Verdict

The printed curves (v2, Figs. 3 and 4) are reproduced, over the whole range |dv/v| <= 0.1, with the reverse rate of n + p -> d + gamma left at the standard 2.22 MeV. They are not reproduced when that exponent follows the paper's own B_D(v). The plan's fail test is not triggered.

This is an inference from printed curves. The authors' code was not seen. A run in which B_D(v) enters no rate at all gives the same curves, so the two cannot be told apart.

## What the paper states

PRyMordial; mn - mp = 2.493 (1 + dv/v) - 1.2 MeV; m_e proportional to v; weak rates times 1/(1 + dv/v)^4; B_D(v) from a pi, sigma, omega exchange model (Fig. 2); thermonuclear rates times v^0.25. The text does not mention the reverse rates. v2 thanks Meyer and Meissner for conversations "which revealed a coding error in our earlier results".

## Method

Curves taken from the vertices of the vector figures in the arXiv source. B_D from Fig. 2: 2.367 MeV at +1 %, 2.082 at -1 % (d ln B_D / d ln v = +6.4). PRyMordial (repository head 725d8a8, unmodified on disk), PRIMAT rates, attributes replaced at run time. Second code: the R500 network.

## Slopes at +-1 % (d ln / d ln v)

| | Yp | D/H |
|---|---|---|
| Paper, Figs. 3 and 4 | -2.81 | -1.97 |
| PRyMordial, reverse rate unchanged | -2.85 | -1.88 |
| PRyMordial, reverse rates changed | +1.55 | -25.3 |
| R500 network, unchanged | -2.87 | -1.88 |
| R500 network, changed | +1.53 | -24.7 |

Larger shifts, unchanged reverse rate (paper; run):

| dv/v | Yp | D/H x 1e5 |
|---|---|---|
| +0.02 | 0.2338; 0.2329 | 2.364; 2.370 |
| -0.02 | 0.2616; 0.2611 | 2.550; 2.549 |
| +0.1 | 0.1820; 0.1799 | 2.069; 2.063 |
| -0.1 | 0.3202; 0.3197 | 2.980; 2.982 |

With the changed rate, D/H at +-0.02 is 1.48 and 4.06 (paper 2.36 and 2.55). Standard run: Yp 0.24689, D/H 2.454 (paper 0.247, 2.457).

## Alternatives tested

| Alternative (slopes Yp; D/H) | Unchanged reverse | Changed reverse |
|---|---|---|
| Only the n + p reverse rate changed | | +1.55; -25.4 |
| Only the other deuteron reverse rates changed | -2.85; -1.76 (also fits) | |
| Lifetime held at 878.4 s | +2.30; +1.06 | +6.71; -22.3 |
| Lifetime held, v^-4 still applied | +5.23; +2.82 | +9.63; -20.7 |
| n + p forward rate not scaled as v^0.25 | -2.85; -1.83 | +1.55; -25.3 |
| No v^0.25 on any rate | -2.86; -1.43 | +1.54; -25.1 |
| m_e unchanged in the plasma | -2.77; -2.04 | +1.63; -25.5 |
| NACRE II rates | -2.85; -1.80 | +1.55; -25.1 |
| Nucleon mass in eta scaled as v^0.25 | -2.86; -1.37 | +1.54; -24.9 |
| Sign of the B_D response reversed | | -7.3; +21.5 |

Lifetime: their Fig. 1 shows a change of the n -> p rate of 0.071 at low temperature for 1 %, which is the value with lifetime computed from Q, m_e and G_F (0.070). So the held-lifetime rows do not match their stated treatment.

So only the n + p reverse exponent is fixed by this test. Whether the other deuteron reverse rates were changed is not resolved.

## Notices searched

- PRyMordial repository: 3 issues (all closed), no releases, head of 2026-05-08. No issue or commit title mentions the reverse rate or B_D. `gamma_npdg = -25.815` is a constant in `PRyM_init.py`. Commit diffs and forks were not read.
- INSPIRE lists the journal version (Phys. Rev. D 109, 123506) and no erratum. The APS page itself was not opened.
- Burns, arXiv:2603.22414v2 and its repository bbn-sensitivity-atlas: searched by text and file list; no variation of v or of B_D was found, so the point does not arise there.
- arXiv:2609.18168 was searched for Burns, PRyMordial and detailed balance; no notice about this was seen. The other citing papers were not all read.

## Not explained

- The v1 figures (helium slope +2.70, D/H +1.21, standard Yp 0.2635) are not reproduced by any variant tried. The "lifetime held, unchanged reverse" row is near in slope but has the standard baseline.
- Residual at +0.1: helium 0.0022 low in our run. Versions, interpolation of B_D and their settings are unknown.
- The curves at dv -> 0 sit 0.0006 (Yp) above the printed standard line.

## Limits

Constant shifts only. Downloads (arXiv PDFs and sources) were deleted; data.json keeps the digitised points. Novelty of this remark is unknown until R505.

## After review (R505, 2026-12-26)

This section is in force where it differs from the text above.

- **The v1 digitisation above was wrong** (the helium axis runs 0.18 to 0.30). v1 has a standard value of 0.2468 and slopes +2.30 (Yp) and +1.06 (D/H). The `paper_v1` entry in data.json was a copy of v2 and has been removed; R505 holds the v1 values.
- **v1 is explained:** neutron lifetime held at 878.4 s with the reverse rates unchanged gives +2.31 and +1.08, and all six points agree within 0.0002 in Yp and 0.01 in D/H x 1e5. Linking this to the coding error that v2 acknowledges is an inference.
- **Fair wording:** the curves of arXiv:2402.08626v2 (Figs. 3 and 4) are reproduced to within reading and version differences when the deuteron reverse rates keep the standard binding energy, and are not reproduced when those rates follow the paper's own B_D(v). This is inferred from the figures; their code was not seen.
- **Not claimed:** that their code does this, that it was deliberate or careless, that B_D is ignored everywhere in their calculation, corrected bounds in their name, anything about the journal text, or novelty. A second change cancelling the reverse-rate effect was not found and cannot be excluded without the code.
