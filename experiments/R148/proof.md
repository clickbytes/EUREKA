# R148 · Reservoir work and charge gauges

**Result ID R148/Q1 (conditional classification).** Three positive conserved amounts (X,Y,Z) are measured in mol on one common basis; (n=X+Y+Z>0). The target boundary contains exactly these amounts and has energy Φ in J. An exchange direction means a reversible operation that changes the target's conserved composition while a named reservoir supplies the corresponding exchange. Reservoir readings are in J/mol and are calibrated against the same target boundary. No heat, mass-energy conversion, or uncounted charge is inferred.

## Fixed-total exchange and the loop test

At fixed (n), set (x=X/n, y=Y/n, z=1-x-y), in the open composition triangle. Write an extensive homogeneous potential as Φ=n f(x,y) J. The independently measured exchange works against (Z), with signs chosen as work added to the target, are

\[d_1=\Phi_X-\Phi_Z=f_x,\qquad d_2=\Phi_Y-\Phi_Z=f_y,\]

in J/mol. Dimensions follow because (n) is mol and (f,d_i) are J/mol. For (C^2) potentials, equality of mixed partials gives \(\partial_y d_1=\partial_x d_2\). Conversely, on the simply connected triangle, a continuously differentiable field \((d_1,d_2)\) with this equality has a potential, unique up to an additive constant in (f); therefore fixed-total endpoint differences are path independent and \(\Delta\Phi=n\int(d_1 dx+d_2 dy)\). On a punctured domain, vanishing curl alone is insufficient: all closed-loop periods must also vanish.

**Loop versus gradient controls.** Let \(d_1=a, d_2=b\), constants in J/mol. This is the gradient of \(f=ax+by\); every closed loop integrates to zero. In contrast let \(d_1=-y, d_2=x\), in J/mol after choosing the numerical unit 1 J/mol. Its curl difference is \(\partial_y d_1-\partial_x d_2=-2\). The unit square loop in the (x,y) plane (oriented positively and contained in the triangle after translation and scaling) has integral \(2\,\mathrm{area}\ne0\) J/mol, so no scalar potential exists. A zero loop is necessary but a single tested loop does not establish zero periods everywhere.

## One direction, indistinguishable histories, different totals

For constants \(u>\kappa/4>0\) in J/mol, compare

\[\Phi_A=u n,\qquad \Phi_B=u n+\kappa(Y^2/n-Y).\]

Both are in J. For fixed-total exchanges, \(d_{1,A}=d_{1,B}=0\), while \(d_{2,A}=0\) and \(d_{2,B}=\kappa(2y-1)\). Thus a history exchanging only X against Z, with Y fixed, has identical zero work in both models at every point. Choose the same path at \(y=1/2\), with \((x,y,z)\) going from \((1/4,1/2,1/4)\) to \((3/8,1/2,1/8)\). At total \(n_1=1\) mol the model-B residual is \(-\kappa/4\) J; at total \(n_2=2\) mol the same composition path has residual \(-\kappa/2\) J. Both models predict the same measured path work (zero), yet the residual energy differs across totals.

This explicitly shows that one exchange direction cannot reconstruct the composition potential, even if measured over a full path. The ambiguity is not merely an energy-zero constant. On the other hand, with both directions calibrated throughout the open triangle and the loop condition satisfied, all fixed-total differences are determined; \(f\mapsto f+C\) leaves them unchanged and adds \(Cn\) to the energy. If homogeneity across totals is not independently assumed, an arbitrary function \(g(n)\) also remains: it contributes no fixed-total exchange difference.

## Boundary partitions and zero cases

For the same complete isolated boundary, a partition into target T and reservoir R obeys \(\Delta\Phi_T+\Delta\Phi_R=0\) when these are the only changing energy stores. In partition 1, all receiver contents are included in T and one external reservoir is R. In partition 2, a transfer cell is moved from R into T; its energy increment \(w\) is then counted on the T side, while the remaining reservoir increment changes from \(-\Delta\Phi_T\) to \(-\Delta\Phi_T-w\). Whole-boundary balance is unchanged. Therefore an apparent target-only balance depends on the specified boundary; a missing transfer-cell term is not a new physical source. If heat, field, support, or work stores cross either boundary, they must be named and added.

At zero displacement, \(\Delta X=\Delta Y=\Delta Z=0\), exchange work is zero for every regular model and cannot identify a slope or potential. With only one accessible direction, the residual above is invisible. With both directions, gradients are locally tested; loops test integrability. Along a closed path, a nonzero measured integral refutes a state potential with the declared boundary. A zero observed loop is only evidence for that loop. Along an open path, the integral gives one endpoint difference but says nothing about unvisited directions or compositions. No conclusion here assigns missing heat or converts amount to mass.

## Reproducibility and limits

Pinned source context: EUREKA base `0fcf5b308bc77e0996fe9dfa679e129dd9ec1fd3` as specified by frozen PLAN; local comparison inputs P088/F05, P080 and R142 (see repository paper registry and `experiments/R145/proof.md` §4); MATTER `related/MATTER/iterations/I-0032.md` at `docs/pins.json` MATTER SHA `bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323`. The exact local source paths are `papers/P088/registry.json`, `papers/P080/registry.json`, `experiments/R142/proof.md`, `experiments/R145/proof.md`; the pin manifest is `docs/pins.json`. These are premises and comparison vocabulary, not empirical evidence for this constructed family.

The result is a mathematical classification for a common mole basis, a stated boundary, reversible exchange readings, and a differentiable homogeneous potential. It does not establish that a real reservoir realizes either example or that any proposed charge-energy relation is physical. The open question is which independent boundary measurement fixes the absolute term, if any.

## What is actually read by the apparatus

Use charge vectors $e_1=(1,0,-1)$ and $e_2=(0,1,-1)$ and composition $z=(x,y)$. A reversible transfer $dq_T=n(e_1 dx+e_2 dy)$ is balanced by $dq_R=-dq_T$. At fixed other extensive coordinates let $p_T=\nabla f$ and let $p_R$ be the two differences of reservoir chemical potentials against Z, sampled along its actual path. The required mechanical work **on both** per differential is
$$dW=n(p_T-p_R)\cdot dz,\qquad dE_R=-n p_R\cdot dz.$$
With matched heat and all other energy changes removed or zero, $dE_T=dW-dE_R$. A work store changes by $-dW$ in the isolated whole. The preceding two-partition equation includes that store in the complement. Moving a cell changes the assigned target increment by its actual measured change w. For instance with ideal constant $p_R=(0,c_R)$, the path below transfers $\Delta E_R=-nc_R/4$, so $\Delta W=Q-nc_R/4$. Counting this reservoir in the target gives $\Delta W$ rather than Q. A target that gains heat or does expansion work also needs those signed terms. The assumption of constant reservoir potentials requires a suitable large or regulated source with all regulation work counted.

Write the reconstructed target gradient as $\tilde p=p_T+\beta(z)$ after reference correction. Then the input to R147 is the actual **rest energy** difference
$$Q=n\int\tilde p\cdot dz-n\int\beta\cdot dz.$$
This assumes the entire changing rest energy is accounted for by this exchange. With exact references β=0. With two unknown constants, the correction is $n\beta\cdot\Delta z$ and the residual is linear in charges up to $Cn$. Two independent calibrated reference differences spanning the plane fix β. With composition-dependent bias, every period can vanish while an arbitrary smooth gradient remains. The change $f\to f+g,\ \beta\to\beta-\nabla g$ preserves all readings. This can be physically hidden in the reservoirs too on a given protocol by changing their energy along the complementary path by the opposite amount. Repeating the same path at a second n with the same unknown intensive bias merely scales both terms by n.

For a concrete alias, use measured zero field. Compare $f=u,\beta=0$ with $f=u+\kappa(y^2-y),\ \beta=(0,\kappa(1-2y))$. At x=1/4 go from y=1/4 to 1/2. All loops give zero, but Q differs by $-n\kappa/16$ (−κ/16 and −κ/8 in joules at 1 and 2 mol with κ numerically in J/mol). Reverse the path to make the residual positive. Any common linear background may also shift both changes upward. Thus two totals and closed work alone do not identify Q. With only constant biases, a change of the measured potential vector between compositions proves nonlinearity. Equivalently a midpoint energy difference $f(z+h)-2f(z)+f(z-h)$ cancels every affine term, here giving $2\kappa h_y^2$. Vanishing for every interior segment implies affine f by continuity. Under arbitrary gradient bias this criterion needs independent calibration of the bias variation or a separate complete mixing balance. No loop removes a conservative gradient.
