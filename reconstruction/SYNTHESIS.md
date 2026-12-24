# Synthesis · How many premises do the cases need together?

Later version for 36 cases: [second synthesis](SYNTHESIS-2.md).

**This page asks how few assumptions are needed, taken together, to rebuild eleven known results of physics. A smallest number of laws is not defined without a fixed list. In our list, about 26 entries are laws or symmetries, 23 to 35 depending on convention. They are not shown to be independent or minimal. We know no single model of all of them.** The other entries of the list say which systems are meant, or fix words or the choice of description. The number counts entries of the list (the "ledger"), and those entries alone do not give all eleven results.

The eleven results: the link between mass and energy, the transformation between moving observers, the slowing of moving clocks, the energy and momentum of quantum waves, the uncertainty relation, the laws of light, equal fall of bodies, the inverse-square law of gravity, Einstein's equations of gravity, the redshift of distant light, and the growth of entropy.

Run [R231](../experiments/R231/RUN-001.md) · [plan](../experiments/R231/PLAN.md) · [paper P120](../papers/P120/paper.pdf). Result: CONDITIONAL, corrected after [internal review](../experiments/R231/review.md) by a separate worker (not peer review). [FR12](FR12.md) and [FR13](FR13.md) are used as reviewed. The ingredients are known physics.

**The counts refer to the eleven-case ledger**, kept as [ledger-snapshot.json](../experiments/R231/ledger-snapshot.json) (`premises.json` at commit 0d718c1). Cases added to [premises.json](premises.json) later are not counted.

## Why no smallest number

Any finite list can be written as one sentence, or split into arbitrarily many independent ones ([F03](../experiments/R231/F03.md)). What survives rewording is the set of worlds a theory excludes, which statements imply which, and, for a fixed theory class, the number of free constants.

## The counts

| stage | entries |
|---|---|
| ledger | 70 |
| used (NEEDED or UNRESOLVED somewhere) | 65 |
| after three substitutions already made by the ledger tool | 62 |
| after [F01](../experiments/R231/F01.md): fourteen derived, one domain clause added | 52 |
| of these, laws and symmetries | **26 (range 23 to 35)** |

| what moves the 26 | value |
|---|---|
| one class rule (UNQ in; SCL, NOF out) | 25 |
| conservation traded for strictness and separation | 25 |
| conservation traded, and SCL and NOF as domain | 23 |
| eight contested derivations refused, UNQ in | 35 |
| one metric as the premise (route B, asserted, not proven) | 23 |

## The list

| class | criterion | entries |
|---|---|---|
| Law (20) | about the laws themselves, not a symmetry | ACT action · CON conservation · MET one metric · FST first derivatives · QNT steps of action · CNT steps counted by the coupling · SPC step depends on species · RAT constant rest-energy ratios · NOF no other force · BOR outcome rule · SHW one wave for both statistics · DIM three dimensions · LOC locality · VEC light is a vector field · ANA smooth weak field · BND bounded energy · ATT attraction · MTO metric only · ORD second order · ALP constant couplings |
| Symmetry (6) | unchanged under a group, or a property of the group | REL relativity · ISO isotropy · HOM homogeneity · FIN finite invariant speed · NBG no fixed background · SCL light has no scale |
| Domain (18) | choice of system, state or regime | CLS PER PRE CEN LNK LIN LNE FLT SPR CEL KER RAY CUR COM EVO COS PHN, and WSF (weak static field, negligible Λ) |
| Definition (8) | choice of description | UNQ STR PHA OMG ADD MON CGR REG |

Full texts are in the snapshot; WSF is new.

## What was derived

| removed | from | price |
|---|---|---|
| BOO, WAV, LGT | FR02, FR04, FR06 | continuity in FR02 is unresolved |
| GLO | REL, FIN | none |
| ONE | REL and FR02 | REL must cover all processes; its text should say so |
| MES, DIV, SRE, TOR | action, metric only, matter sees only the metric | ACT covers all the laws involved, gravity included |
| PFF, FLX, ALG, SRC | FR07, and FR09 with LOC in weak static fields | WSF added; FR08 becomes a limit of FR09 |
| MUL | counting | none |

**Not removed:**

- **One metric.** For point bodies it adds nothing to one shared symmetry and constant ratios of local rest energies. FR09 uses it for all matter, and that use is not derived.
- **Conservation.** It follows from one action covering whole events with its symmetries and free, separate incoming and outgoing bodies ([FR12](FR12.md)). Those are stronger premises; no reduction is shown.
- **One wave for both statistics.** Folding it into the outcome rule would be rewording.
- **The sign of G.** Attraction stays an input. **Λ** is free.

## What is missing from the list

Premises that the case pages use and the ledger lacks: continuity of frame changes (FR02); phase matching and two or more dimensions (FR04); negligible self-gravity (FR07); static sources (FR08); minimal coupling (FR09); growth of the Planck mass and of Λ and two gradient terms (FR10); six premises of the reversal no-go and "start below equilibrium" (FR11); position dependence of a scalar passive mass (FR07); reversibility of the finite models (FR11). [Proposed entries](../experiments/R231/ledger-changes.json).

## Route B: one metric

"All matter and light couple minimally to one Lorentzian (one time direction) metric and to nothing else that picks a frame" would replace relativity, isotropy and homogeneity, locally. It assumes what [FR02](FR02.md) reconstructs: the signature (a finite speed) and the quadratic form. The implication is asserted, not proven.

## Independence and consistency

- Universal statements hold in an empty world. With a localized clock of finite energy assumed to exist, two readings give a contradiction: "no other field present" taken literally; or global flat spacetime, which is stronger than "space is flat", together with the gravity equation. Each premise is meant in a domain.
- With domains, the 21 classical premises have a model (general relativity, Maxwell, matter; standard theory, not checked here). The five quantum premises have one on a fixed background. A single model of all 26 is not known.
- Within the classical 21: 11 independent (ATT, ORD, NBG, DIM, SCL, ANA, BND, VEC, FST, ALP, NOF); 2 conditional on a convention (RAT, MTO); 8 unresolved (ACT, CON, MET, LOC, REL, ISO, HOM, FIN). Against all 25 others, none is proven independent ([F02](../experiments/R231/F02.md)).
- NBG, LOC and RAY are not shown to be needed by any case.

## What it does not mean

- Not that physics has 26 laws.
- Not that they rebuild known physics. The outcome rule, quantization, composite systems, spin and statistics, quantum field theory, the gauge group, matter content and the past state are assumed or absent ([F05](../experiments/R231/F05.md)).
- Not that all of them are exact. Several hold only in a domain. Light-by-light scattering has been observed, so the free, linear light of FR06 is a classical limit.
- Not that constants are fixed. $G$, $\Lambda$, every mass and coupling stay free ([F04](../experiments/R231/F04.md)). $c$, $\hbar$, $k_B$ are unit conversions; that they are universal is the physics.

## Open

- One model of all premises, or a proof that there is none.
- Independence of the eight unresolved entries.
- The sign of G from an energy condition stated for every field.
- A proof of route B, or of the symmetries from a theory without background, without assuming the cone.
- A case that needs NBG or locality.
