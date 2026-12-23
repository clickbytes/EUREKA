# R187 · What changes when the photon cap is tilted?

2026-12-23 · coordinator · Atlas 18. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls.
Base f67b734. A01/A05/A09. R186, STO docs/moving-calorimeter.md and P098 transfer context. Same lab and boundary. Replace coaxial cap by unit axis a with n·a≥μ, −1≤μ≤1. Let P be the initial vector momentum multiplied by c, in joules, E²=U²+|P|², U>0, E>0. W>0, finite photons. Permit arbitrary impact geometry, no additional work or loss. All directions in one inertial lab. The only optimization is over angular support, no uncertainty or calibration model.
1. F01 characterize all mean directions with an explicit finite realization. Reformulate extrema using distance of −P/W from this truncated unit ball.
2. F02 independently derive the minimum gain, all single-ray comparison conditions and angular branch with a forward direction outside the cap.
3. F03 independently derive the maximum gain via projection. Separate interior stop, spherical face, plane face and rim, including collapsed sets and axis degeneracies.
4. F04 derive inverse lower and upper lab energy bounds at prescribed Q via branch tests. Check strict monotonicity of the envelopes, continuity and all invalid roots. Include P=0, Q=0 and μ=±1.
5. F05 verify exact oblique controls, e.g. P has parallel 3 and transverse 4 J, U=12 J, E=13 J. Test a genuine rim versus a two-ray face, and recovery of R186. No experimental claims. Next consider constraints on the donor.

One analytical batch. F01 → (F02,F03 independently) → F04 → F05. Separate hand reviewer. Stop per target at proof, counterexample or scoped obstruction. Preserve failures and amendments. No simulation, fit, experimental or novelty claim. Exact symbolic tolerance zero. Replay .venv/bin/python experiments/R187/check.py, .venv/bin/python experiments/B02/check.py and .venv/bin/python tools/check.py --analytical --pins.
