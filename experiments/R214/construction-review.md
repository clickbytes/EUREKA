# R214 · Construction challenge and corrections

The initial reviewer tested exact inputs and reciprocal records, but the stated totals (1067 and 1195) did not specify the range of numerators. They are withdrawn as evidence. The coordinator fixed the range explicitly in [replay.py](replay.py). For all ordered x triples in {1,2,3,4} and u=n/8, n=1,…,96, there are 6144 records per arm. The pair arm admits 2519 and rejects 3625. The common arm admits 3436 and rejects 2708. For each admission the checker sums the returned pieces in a separately specified order and recovers all four ratios. It repeats after swapping the channels. All pair results agree with the independent [capped-simplex calculation](incidence.md).

## Corrected interpretation

A draft treated the three window shares as disjoint shares summing to one and used the sum of all three ratios in both arms. Both steps are invalid. Only the disjoint pieces sum to one after normalization. Window shares repeat the shared contributions. For x=(1,1,1) the mistaken rule admits u=5/2 in the pair arm, contradicting [the direct obstruction](witness.md). Use the largest sum on an allowed mask. For pairs it has two terms. Re-sort reciprocals for the opposite direction.

Changing one A weight makes the discrepancy exactly delta. Shared B total delta/(k−1) then subtracts exactly that discrepancy. Every window has A at least one, so its B total is at least delta. Its shared B is 2 delta/3 or delta/2, leaving positive exclusives. See [the full proof](RUN-001.md). Endpoints are always strict here. The earlier measured-common full-tie exception cannot be copied to the boundary. Equal local and union ratios are already interior.

Adjacent gate slots merge. The independently checked sequences have component counts (2,1,1) and (1,1,2). See [geometry](geometry.md). Run `.venv/bin/python experiments/R214/replay.py` and `.venv/bin/python experiments/R214/geometry.py`.
