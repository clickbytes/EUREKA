# R84 coordinator review and independent controls

Proca Hilbert mass stress is m²(A_mu A_nu − g_mu_nu A²/2),
whose four-dimensional trace is −m²A². For w²=k²+m²,
longitudinal polarizations e_+=(k,w,0,0)/m and e_-=(k,−w,0,0)/m
are transverse to their respective on-shell momenta (w,±k,0,0).
Superpose real plane waves with chosen phases at the same event.
Their sum has squared norm −4k²/m² and their difference has
squared norm 4w²/m². Both solve the linear Proca equation;
therefore massive Proca trace can have either sign locally.
Massless Maxwell trace is identically zero in four dimensions;
no longitudinal limiting amplitude is assumed.

For orthogonal massive scalar Fourier modes, cross contributions
vanish under full cell/period averaging. The integrated trace is
−sum E_j m²/w_j². Divide by positive E and use positive weights
summing to one; each endpoint bound follows from termwise
nonnegativity and equality requires support only on endpoint modes.
At fixed E and zero P, compare a homogeneous massive mode with
a balanced pair at ±k. Their trace difference is E k²/(k²+m²)>0.
These are periodic mode records, with no isolated-wall stress.
This is the P016 reconstruction obstruction for record (E,P).

Coordinator check: .venv/bin/python experiments/R84/coordinator_check.py.
The initial assertion compared a simplified expression with a
structurally different rational expression; subtracting and
simplifying corrected the test. The derivations were unchanged.
