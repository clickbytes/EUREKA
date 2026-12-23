# R180 · Which boundary terms restore the integrated trace?

2026-12-23 · coordinator · Atlas 11. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls.
A06/A07/A09. Base 0ca2b05. [R69](../R69/trace.md), [R85](../R85/boundary.md), R144, R178–179. STO docs/moving-calorimeter.md, proofs/correspondence.py E6/E6c and docs/pressure-radiation-stress.md. P095/F05 concerns a different slicing. Reconstruct the earlier fixed-volume law explicitly, then test a moving finite control volume.
Lab x⁰=ct, flat −+++, SI. Symmetric stress tensor T, e=T⁰⁰, gᵢ=T⁰ⁱ/c momentum density, S=c²g, Π spatial momentum flux. Allow ∂t e+div S=s, ∂t g+div Π=f with assigned sources. Smooth fields on the moving region and boundary, outward unit n, signed boundary speed w. X(t) is a chosen origin, not necessarily a centroid.
1. F01 derive energy and momentum balances on the moving region, distinguish outward from inward flux, include transport and source.
2. F02 derive exact spatial negative trace L via G=∫(r−X)·g, with relative momentum flux and source moments. Check independence of translating X(t).
3. F03 independently derive the energy centroid velocity under these sources and moving boundary. Construct a counterexample to identifying it with c²P/E for a subsystem.
4. F04 integrate over a finite laboratory window, specialize to the isolated whole, distinguish endpoint matching, center velocity, zero-mass case and the rest-frame stationary result.
5. F05 verify via exact controls including constant positive energy density with zero momentum in a growing region, a moving cut across a nonzero uniform momentum density, and stationary radiation pressure in a spherical cavity with wall tensions. Separate external traction from complete-system stress. No wall energy law inferred. Next ask what wall energy is necessary if a surface dominant energy inequality is imposed.

One analytical batch. F01 → (F02,F03 independently) → F04 → F05. Separate hand reviewer. Stop per target at proof, counterexample or scoped obstruction. Preserve failures and amendments. No simulation, fit, experimental or novelty claim. Exact symbolic tolerance zero. Replay .venv/bin/python experiments/R180/check.py, .venv/bin/python experiments/B02/check.py and .venv/bin/python tools/check.py --analytical --pins.
