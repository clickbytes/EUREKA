# R413 · Independent review

2026-12-25 UTC · 03:04:42 independent pencil test · 03:06:48–51 review and replay.

I reconstructed the longitudinal matrix for U_t=B U_x in order p,q,v,r. Its nonzero entries are B₁₂=G/(3D), B₁₃=h(3b−1)/(3D), B₂₁=1, B₃₁=3b−1, B₃₄=−b, B₄₃=−1. Multiplying on the left by diag(3D,G,h,hb) yields symmetric off-diagonal pairs G,h(3b−1),−hb. This confirms both the energy and the sign of the outgoing flux −Uᵀdiag(3D,G,h,hb)BU/2. The action expansion agrees because the mixed term p r cancels in the Legendre transform with r a displacement divergence. The flux and energy units differ by c.

I checked the repeated root independently. At K=0, h=1, D=−3b, G=−1, both signs of 1/√3 have multiplicity two. The rank of B−λI is three for b=1/2 and two for b=1/3, confirming the need to distinguish resonance from regular coincidence. At D=0 a spatially constant arbitrary p(t) with zero remaining fields solves the undivided system. No divided estimate applies there. In the positive branch D−bG=4K−b(4K+2h), which gives the quoted cone including equality. In F05 the quantity of amplitude √(G/(bD)) is R. For P=0 the density r carries the extra factor D/(4K), tending to one along the stated path. Both give the same obstruction to uniform control.

Root command `.venv/bin/python -B experiments/R413/check.py` passed F01–F05. Accept as a constant-background linear estimate for the specified form and boundaries. It does not settle nonlinear stability or the physical sign of every alternative action.
