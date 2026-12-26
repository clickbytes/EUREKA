# R569 · Independent review

**Scope:** independent mathematical audit of E-526 at EUREKA `0bf0967c255144825154c66bb80f30f0e9f43bcb`, including the connected R570 exclusion step. This review is conditional on the stated pure matter-era mode equation, fixed-sign positive-square response, proper-time frame, and positive normalized gates. It is not a physical-law or empirical validation.

## Findings

The log-law signs hold on every branch, including arbitrarily large field amplitude. Writing `z=u²`, `P=f'`, and `R=z/(1+z)`, differentiation of `z`'s third-order equation gives, at `f''=0`,

`f'''=-(P³+6P²/t+(6/t²+4ω²)P+8ω²R/t)`

for `f=ln(1+z)`. For `P>0` every bracket term is positive. For `P=-v<0`, the equivalent bracket is `-v[(v-3/t)²+4ω²-3/t²-4ω²/(t|ξ|)]`, where `ξ=u'/u`. The inflection condition gives `|ξ|≥sqrt(ω²+1/t²)-1/t≥3ω/4` when `ωt≥4`; hence the remaining factor is at least `ω²(4-3/16-4/3)>0`. Thus `f'''<0` for positive slope and `f'''>0` for negative slope. This argument does not assume small `u`; saturation is retained through `0<R<1`. Direct-square signs follow by deleting the `P³+6P²/t` terms and replacing `R` by `z`; the negative-slope factor is `4ω²+6/t²-4ω²/(t|ξ|)>0`.

At nodes, `f''>0`; at turns, `f''<0`. Therefore an inflection cannot be a node or turn, and `ξ` is defined there. The bound on `ξ` follows from `ζξ²-2ξ/t-ω²=0`, `ζ≤1`: `ω²≤|ξ|²+2|ξ|/t`. The checker verifies the evolution identities and rational inequalities, while this sign argument supplies the general branch proof.

The exclusion logic is sound under BN1–BN4. The duration bound gives at most one interior stationary point of `f`. On either connected strict-sign component of `f'`, every zero of `f''` has the same strict crossing orientation; two such zeros would require opposite orientations somewhere between them. So a fixed nonzero level of `f'` has at most two solutions, and a zero level at most one. A residual `b+(c-s)t+kf(t)` cannot have four distinct interior zeros: Rolle would require three intersections of `f'` with one fixed level. The zero-field and zero-gain branches reduce to affine records and are correctly excluded from the nontrivial argument.

For gates, the relevant comparison is each row’s actual `G_j(ell)`, not the value of the line at a nominal epoch. Positive normalized exposure preserves pointwise ordering; strict residual margins therefore provide one ordered interior witness per gate, and five alternating signs imply four distinct roots. The closed per-row budget must include reference-image uncertainty. Equality at a boundary does not exclude a tie. These conditions are explicit in BN4.

## Connected five-gate check

The R570 use of R569 is valid only when both hypotheses are compared to the same five **gate-specific images** of the witness line (or their discrepancy is included in the closed budgets). For arithmetic log-level gates this image depends on the specified centroid. For nonlinear ordered kernels such as `T_k[Y]=k log⟨exp(Y/k)⟩`, an affine input has a finite-aperture correction; equal centroids alone do not fix equal images. The R570 notes state the needed common-image/budget premise, so the theorem is conditional as written. Do not simplify that premise to centroid matching for nonlinear transfer.

## Verification

Command: `.venv/bin/python -B experiments/R569/check.py`
Result: exit 0; PASS BN1 square evolution and logarithmic curvature; PASS BN2 logarithmic evolution identity; PASS BN3 inflection signs and axis-speed budget; PASS BN4 pointwise ordered levels and transfer signs; PASS BN5 nonconstant log-average bias and zero-branch assumptions. The checker is an identity/control suite, not a proof of arbitrary gate calibration or of the physical premises.

**Mandatory corrections:** none to R569’s theorem under its declared premises. Preserve the gate-image qualification when citing R570, as stated above.
