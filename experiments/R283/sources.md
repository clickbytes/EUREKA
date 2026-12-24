# R283 sources

Base: branch research/FR-reconstruction, head d1b2082 at the start of work. Premise keys and the INS count: `git show 1394edc:reconstruction/premises.json`. STO was not searched in this run; no STO premise is used.

## Repository

| source | opened | used for |
|---|---|---|
| [FR28](../../reconstruction/FR28.md), [FR29](../../reconstruction/FR29.md), [FR38](../../reconstruction/FR38.md), [FR42](../../reconstruction/FR42.md), [FR25](../../reconstruction/FR25.md), [FR46](../../reconstruction/FR46.md) | read | premises and comparison |
| [R248/F02](../R248/F02.md), [R248/F03](../R248/F03.md), [R248/F04](../R248/F04.md), [R258/F03](../R258/F03.md), [R272/F02](../R272/F02.md) | read in part or in full | memory countermodel, frames, causality |

## External, opened 2026-12-24

| source | depth | URL |
|---|---|---|
| Huberman et al., Observation of second sound in graphite at temperatures above 100 K | arXiv PDF, text of the first pages and searched passages; figures not viewed; published version not opened | https://arxiv.org/abs/1901.09160 |
| Gavassino, Can we make sense of dissipation without causality? | arXiv abstract only | https://arxiv.org/abs/2111.05254 |
| McNelly et al., Heat pulses in NaF: onset of second sound, PRL 24, 100 (1970) | abstract (OpenAlex record) | https://doi.org/10.1103/PhysRevLett.24.100 |
| Jackson, Walker, McNelly, Second sound in NaF, PRL 25, 26 (1970) | abstract (OpenAlex record) | https://doi.org/10.1103/PhysRevLett.25.26 |

Standard results, source not opened: the Cattaneo form of the heat law, Guyer–Krumhansl equation, Debye phonon model, Landau two-fluid equations, fading memory (Coleman–Noll), Einstein fluctuation formula, Green–Kubo formula, Goldstein–Kac walk. Nothing is claimed as new.

[Internal review](review.md) and [its checks](review_independent.py) by a separate worker were used for the corrections of 2026-12-24. Hiscock and Lindblom on acausal diffusion: from memory, not opened.
