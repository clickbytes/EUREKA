# R228 sources

Pinned inputs, read-only: STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`. time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` was not opened.

## Repository

| source | opened | used for |
|---|---|---|
| STO `docs/theory.md` | read | selection rule, T4, E1b, E4, E7, E8, E10, C1, C5, F1–F3, G1–G3, L15, L16 |
| STO `docs/correspondence.md` | read | dictionary, frozen sector |
| STO `proofs/correspondence.py`, `proofs/theory_space.py`, `proofs/closure.py` | E7 and L16 functions; C1–C5 docstring | exact content of E7, L16, C1 |
| [FR07](../../reconstruction/FR07.md), [R224](../R224/RUN-001.md) | read | weak-field input |
| [FR08](../../reconstruction/FR08.md) | read on 2026-12-24 after review (the first version had only the R227 plan) | weak-field comparison |
| [P039 registry](../../papers/P039/registry.json), [R207 F04](../R207/F04.md) | read | checked for overlap; not used |
| [program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) | read | hypothesis |

## External, opened 2026-12-24

"PDF text" means the passages named were read from extracted text. "Abstract" means a fetch tool's summary of the abstract page.

| source | depth | URL |
|---|---|---|
| Curiel, uniqueness note, restating Lovelock 1972 as Theorem 1 | PDF text, pages 1–2; Theorem 2 of that note not used | https://arxiv.org/abs/1601.03032 |
| Lovelock 1972, J. Math. Phys. 13, 874 | search result of the abstract only | https://doi.org/10.1063/1.1666069 |
| Clifton, Ferreira, Padilla, Skordis, section 2.4.1 | PDF text | https://arxiv.org/abs/1106.2476 |
| Navarro and Navarro, Lovelock's theorem revisited | introduction and a few theorem statements | https://arxiv.org/abs/1005.2386 |
| Will 2014, Living Reviews: Cassini, Table 4, perihelion | PDF text | https://arxiv.org/abs/1403.7377 |
| Abbott et al. 2017, GW170817 and GRB 170817A | abstract | https://arxiv.org/abs/1710.05834 |
| Abbott et al. 2019, tests of GR with GW170817, polarization section | PDF text | https://arxiv.org/abs/1811.00364 |
| Freire et al. 2012, PSR J1738+0333 | PDF text: abstract and dipole passages | https://arxiv.org/abs/1205.1450 |
| Lee et al. 2020, short-range inverse-square test | abstract | https://arxiv.org/abs/2002.11761 |
| Jacobson 1995 | PDF text, derivation passages | https://arxiv.org/abs/gr-qc/9504004 |
| Deser 1970 | abstract | https://arxiv.org/abs/gr-qc/0411023 |
| Padmanabhan 2004 | PDF text, conclusions | https://arxiv.org/abs/gr-qc/0409089 |
| Ellis et al. 2011, trace-free equations | abstract | https://arxiv.org/abs/1008.1196 |

Standard results, source not opened: Noether's second theorem, the Fierz–Pauli propagator and vDVZ discontinuity, Brans–Dicke field equations, `f(R)` field equations, tensor-wave speed in scalar–tensor theories. Where possible the check scripts verify the used formulas.
