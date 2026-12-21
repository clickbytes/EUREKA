# R79 · T05 Same RAR acceleration, different optical bending

**Status:** conditional weak-field construction. The RAR formula is used as a prescribed profile; neither decomposition is claimed to solve a complete field equation or to be an empirical identification of the source.

## Finite dynamical profile and boundary choice

Use the historical reported relation `g_obs=g_bar/[1-exp(-sqrt(g_bar/g†))]`, with `g_bar=GM_bar/r²`, for `r∈[r_in,r_out]` outside the baryonic source. Define positive inward acceleration magnitude and dimensionless potential by

`g(r)=g_obs(r)>0`, `U'(r)=-g(r)/c²`, `U(r_out)=0`,
`U(r)=c^-2 integral_r^rout g(s)ds`.

The derivative convention gives inward vector acceleration `c² grad U`; the weak metric has `g00=-(1-2U)` and the Newtonian slow-body acceleration is `c² grad U`, with radial component `-g`. Require `max U<<1`. The additive potential convention is fixed by the finite outer boundary; no claim is made about continuing the RAR profile to infinity.

## E8 split and finite-path lensing functional

At first order in weak potentials write a scale/conformal part `U_s=f(r)U(r)` and a GR-form metric part `U_m=[1-f(r)]U(r)`, with `0<=f<=1`. Multiplying the corresponding metrics gives `g00=-(1-2U)+O(U²)`, so every f has the same slow radial acceleration to first order. The spatial metric is `g_ij=[1+2(U_m-U_s)]delta_ij`, giving

`gamma_eff(r)U(r)=U_m-U_s=[1-2f(r)]U(r)`.

The optical index is `n=sqrt(g_ij/(-g00))=1+2U_m+O(U²)=1+2[1-f(r)]U(r)+O(U²)`. For a weak ray approximated by the unperturbed straight segment with impact parameter b and longitudinal coordinate z, confined to `r(z)=sqrt(b²+z²)∈[r_in,r_out]`, the signed transverse deflection toward the center is

`alpha_f = - integral_z1^z2 partial_b n dz`
`= -2 integral_z1^z2 (b/r) dU_m/dr dz`
`= (2b/c²) integral_z1^z2 { [1-f(r)]g(r) + c² f'(r)U(r) }/r dz`.

The last form uses U'=-g/c². It has dimensionless angle: `b/r` is dimensionless, `g dz/c²` is dimensionless; also `c² f'U dz/c²` has the same units. The `f' U` term is required for radial varying share and is absent for constant f.

For constant f this simplifies to `alpha_f=(1-f)alpha_0`, with `alpha_0=(2b/c²)integral g(r)/r dz`. Thus:

- all metric (`f=0`): `alpha=alpha_0`;
- all conformal (`f=1`): `n=1` and `alpha=0`, despite identical slow acceleration;
- constant intermediate share: fraction `1-f` of the all-metric bending.

A radially varying f does not simply multiply the all-metric answer by its average; its gradient contributes through `f'U`. Moreover, shifting the additive constant in U changes the split's f'U contribution unless the boundary normalization (or a full field equation fixing the potentials) is specified. This dependence is a boundary/ansatz issue, not a derivation of a new physical force.

STO E8 states the point-source infinite-path specialization for constant f: `gamma_PPN=1-2f`, `alpha=2(1+gamma_PPN)GM/(b c²)=4(1-f)GM/(b c²)`. The finite integral above reproduces it when U=GM/(c²r), z1,z2→±∞ and the extra exterior/boundary assumptions are supplied. For the finite RAR domain we do not append an unmodelled exterior tail.

## Numerical illustration and limitations

`lensing_check.py` takes `M_bar=10^30 kg`, `g†=1.20e-10 m/s²`, `r∈[10^20,4×10^20] m`, and a ray with `b=2×10^20 m`, `z∈[-10^20,10^20] m`. This path stays inside the declared weak domain. It integrates U from the outer boundary and computes all-metric, all-conformal, constant f=.3, and one radial-varying f signal. It verifies the common acceleration, weak-potential size, signs and units numerically; exact symbolic checks verify the index and derivative formula.

The RAR is reported as an empirical relation in mass-confusion C-0005 and has named alternative explanations. E8 is a checked weak-field metric factorization, not an independent field-equation solution for this RAR source. These model inputs remain separate. No lensing data are fitted or predicted here.
