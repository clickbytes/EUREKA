# R153 · Complete-boundary ambiguity under reservoir swaps

## Result and pinned premises

**R153/Q1 (conditional obstruction).** Reusing the common-mole-basis, three-positive-amount boundary and reversible exchange conventions of R148, the two composition coordinates are \(x=X/n, y=Y/n\), with \(z=1-x-y\), \(n=X+Y+Z>0\). All energies are J, intensive exchange readings J/mol, and the frame is the shared rest frame. The fixed endpoints are \(a=(1/4,1/4)\) and \(b=(1/4,1/2)\), with the straight path at fixed \(x=1/4\). R148/P095’s worked alias is the pinned development input, not independent evidence: R148 proof at `21926ab0b498af5620edf339cf7b96ff7f81ef3d`; P095 at `078fb21ac8a256e07f08096b715f28f69e3f0a3d`. Frozen plan SHA-256: `40e1eb4ad87d334e3cd63d5b0cfedbb12c7b33ab0c0dee98fbc7be1e4be96702` (R148/PLAN.md).

Take target potentials \(f_0=u\) and \(f_1=u+g\), where \(g(x,y)=\kappa(y^2-y)\), \(u>\kappa/4>0\), and \(\kappa\) has units J/mol. Their target exchange gradients are \(p_0=(0,0)\) and \(p_1=(0,\kappa(2y-1))\). The calibrated reading model is \(r=p+\beta\). With \(\beta_0=0\) and \(\beta_1=-\nabla g=(0,\kappa(1-2y))\), both realizations report \(r=(0,0)\) everywhere. Thus the directly observed \(\nabla f+\beta\) is identical despite different target potentials.

## What the store measures

Use R148's reversible, heat-free transfer of n(dx,dy,−dx−dy) mol, supplied by a reservoir with opposite changes, enough inventory and two constant potential differences $q_j=(0,c_j)$ with $c_1\ne c_2$. Count regulation in that reservoir. Write $z=(x,y)$ and include a mechanically linked, composition-indexed energy store in the transfer cell with energy $n h(z)$ and no transferred species. Offsets can make every store positive on the compact path. For each run the calibrated work supplied by an external weight is

$$dW=n(\nabla f+\nabla h-q_j)\cdot dz=dE_T+dE_C+dE_{Rj}.$$

The weight loses dW. The full **displayed** record contains the weight, reservoir change, and two allocation channels $r_j=\nabla f+\beta_j$, $s_j=\nabla h-\beta_j$. The latter share an unknown allocation error. Both channels are logged. Independent true measurements of all three changes would settle Q immediately.

| world | f | h up to a constant | both biases | true (target, cell, reservoir) changes |
|---|---|---|---|---|
| A | u | 0 | 0 | $(0,0,-nc_j/4)$ |
| B | u+g | −g | $-\nabla g$ | $(-n\kappa/16,n\kappa/16,-nc_j/4)$ |

In both worlds, for either named reservoir, $r_j=s_j=0$ and $W=-nc_j/4$. The same identities hold differentially on the straight path or a detour via $(3/8,1/4),(3/8,1/2)$ and on any partition among reservoirs, with W summed segmentwise. Moving the cell into the target makes the measured difference zero in both worlds. Returning along the reverse path flips all changes. Doubling n doubles them.

## Minimal constraint

For any smooth g use $(f,h,\beta_j)\mapsto(f+g,h-g,\beta_j-\nabla g)$ for all j. Label permutations convey no information. Physical exchange of distinct calibrated reservoirs alters W by the measured reservoir difference, yet even infinitely many swaps leave this transformation intact. A known reservoir change plus **independent** cell change gives $Q=W-\Delta E_R-\Delta E_C$. Alternatively a standard traversing the same bias path with known target increment calibrates $n\int\beta_j\cdot dz$ by subtraction, assuming transportability. Then $Q=n\int(r_j-\beta_j)\cdot dz$. Exactly the endpoint functional $n[g(b)-g(a)]$ must vanish on all remaining differences between fits. One scalar anchor suffices and zero fails here. Without bounds, linear g alone supplies every real Q for R155, with positive offsets chosen separately. No closed integral detects this common gradient.

Constant biases give affine energy ambiguity. The centered second difference cancels it, whereas the example gives $2\kappa h_y^2$ per mol for displacement component $h_y$. A general gradient can cancel even this signal. This is a conditional ledger construction, with the system boundary informed by MATTER iterations/I-0032.md at bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323 through R148. No realization of a specific apparatus is asserted.
