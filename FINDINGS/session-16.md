# Session 16 · From clock ratios to a moving thermal receiver

[Download the offline atlas](https://raw.githubusercontent.com/clickbytes/EUREKA/main/atlas/sto.html) · [Chapter index](../docs/STO-FORMULA-TREE.md#chapter-index) · [Evidence ledger](EVIDENCE.md) · [Workflow](../docs/STO-WORKFLOW.md)

This session added 19 chapters, R171–R189 and E-128–E-146, to [R170](../experiments/R170/RUN-001.md). Each chapter contains five linked targets. These counts include controls, reconstructions and obstructions. They do not measure scientific novelty. The source proposal is [Special Theory of Objectivity at 27f8d86](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/27f8d868ed16cc121bd908dd641cb5859611d6a4). New hypotheses are marked where the derivations use them.

## Four reading paths

| Path | Start with | What to check |
|---|---|---|
| 01–05 · Clocks and ratios | [R171](../experiments/R171/RUN-001.md) | Two regular states can give identical clock ratios. Unknown gain and shared errors change the branch test. |
| 06–10 · Motion and duration | [R175](../experiments/R175/RUN-001.md) | Time dependence can hide a spatial gradient. Even known energy and displacement leave room for unequal durations in the point model. |
| 11–16 · Radiation and walls | [R180](../experiments/R180/RUN-001.md) | Moving cuts require relative fluxes. Local tension bounds, shape and heat exchange impose distinct conditions. |
| 17–20 · Energy transfer | [R186](../experiments/R186/RUN-001.md) | Device boundaries, packet direction and recoil decide the invariant gain. The wall law then decides the temperature response. |

## Three exact controls to reproduce

**Same energy and trace, different proper times.** Fix laboratory energy E and duration T. Write X = mc²/E. The normalized trace action I/(ET) is the time mean of X², whereas τ/T is the time mean of X. A constant 5/7 and the equal-time pair 1/7, 1 both give 25/49 for the second moment. Their first moments are 5/7 and 4/7. Reverse the moving parts to make both net displacements zero. Instantaneous changes are prescribed. The apparatus is outside the assigned point contribution. [R179 proof](../experiments/R179/majorant.md) gives the sharp displacement-dependent limit.

**Wall energy at a fixed shape.** With uniform radiation pressure p, no external support, and a thin membrane whose energy density dominates the absolute principal tensions, the integrated tension trace is 3pV. The wall must carry at least half the radiation energy. Exact saturation under the [R182 hypotheses](../experiments/R182/review.md) forces a sphere. For a spheroid with polar radius half its equatorial radius, the infimum is 10/9 of the radiation energy. At this ratio compression is allowed in the calculation and a smooth energy density cannot attain the infimum. [R183 integral](../experiments/R183/energy.md) and the graph at R183/F03 give the full range.

**More rest energy, lower temperature.** A constant-tension wall with energy proportional to area can expand after absorption. At balanced endpoints, if total rest energy increases by a factor 5/4, radius increases by √(5/4), temperature scales by (5/4)^(−1/8) and radiation entropy by (5/4)^(9/8). This assumes the receiver reaches the second equilibrium with no losses. A different admissible wall law makes temperature rise. The [R189 countermodel](../experiments/R189/review.md) also explains why neither prediction determines a clock reading.

## Checks and limitations

Run from the repository root with the pinned inputs in [the analytical workflow](../docs/ANALYTICAL.md).

~~~sh
.venv/bin/python experiments/R179/check.py
.venv/bin/python experiments/R183/check.py
.venv/bin/python experiments/R189/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Each run record links its plan, review and output. Independent workers derived separate branches and a third challenged the results. The [R178 repeat](../experiments/R178/final.txt) includes the late constant-mass control. The [R183 record](../experiments/R183/RUN-001.md) preserves the corrected crossing factor and interrupted replay. In R186 the optimal packet mean on the flat cap face is its center, with individual rays on the rim. Receiver transfer refers to the change in four-momentum. These wording corrections leave the numerical examples unchanged.

The analytical suite checks selected formulas. It does not parse the entire HTML, establish an actual gap law, test material feasibility or decide which model describes nature. No simulation or new measurement entered this session.
