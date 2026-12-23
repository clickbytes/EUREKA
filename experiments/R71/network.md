# R71/T05 · Conditioning of finite-transfer share networks

## Source and model scope

Plan: R71, frozen `3fe9aff`; pinned time-matters commit `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, especially `reviews/moving-calorimeter.md` “Candidate finite transfer check” and D1-068. The conditional conserved-transfer model assumes preferred frame, known fixed p, independently rest-calibrated internal labels x, no hidden channels, and Hamiltonian `H=F(U)+bᵀx` with `F(U)=sqrt((pc)^2+U²)` and `U=U0+(1-b)ᵀx`. A transfer s is columnwise zero-sum, so the baseline U changes to `U-δ`, with `δ=bᵀs`; require U>0 and U−δ>0. This finite model is an explicit extension beyond D1-065's infinitesimal phase-rate theorem, as the source note states. No empirical universality is inferred.

## Exact scalar inverse and sharp conditioning

The measured transfer signal is

`y=ΔH=φ(δ):=δ+F(U-δ)-F(U)`.

Rationalizing the F difference gives the equivalent source form

`φ(δ)=δ[1-(2U-δ)/(F(U-δ)+F(U))]`.

For fixed U>0 and p≠0, `φ(0)=0` and

`φ'(δ)=1-(U-δ)/F(U-δ)`.

On the valid domain `δ<U`, this derivative is strictly positive and strictly increasing in δ because `1-u/sqrt((pc)^2+u²)` decreases with positive u. Thus φ is one-to-one, and every signal interval wholly inside its image maps to one exact closed δ interval `[φ⁻¹(y_lo),φ⁻¹(y_hi)]`. The inverse can be written through `A=F(U)+y-U=F(U-δ)-(U-δ)`:

`U-δ=((pc)^2-A^2)/(2A)`, hence

`φ⁻¹(y)=U-((pc)^2-A^2)/(2A)`.

Require `0<A<|pc|`, equivalent to the positive final inertial energy domain. This inverse is exact. Coordinator correction: an earlier draft used `E'=F(U)+y` in the inversion and missed the subtraction of U, despite the independent executable check already using the correct A variable. Its expression `U-δ=(E'^2-(pc)^2)/(2E')` was withdrawn. For a transfer domain `δ∈[d_-,d_+]⊂(-infinity,U)`, the sharp derivative range is `[m_-,m_+]` with `m_-=φ'(d_-)`, `m_+=φ'(d_+)`. By the mean value theorem, for any two valid transfers in that domain,

`m_- |δ1-δ2| <= |φ(δ1)-φ(δ2)| <= m_+ |δ1-δ2|`.

These constants are sharp as secant bounds in the limit of coincident transfers at the respective endpoints. The inverse Lipschitz constant is exactly `1/m_-`. If `p→0`, `m_-→0` for finite positive U and the inverse becomes ill-conditioned; at p=0, φ(δ)=0 identically and no transfer is identifiable from y. Large negative δ also drives the derivative toward zero and must be excluded or bounded to claim a finite global inverse condition number.

For an interval-valued observed signal `[y_-,y_+]` inside the valid image, apply the displayed inverse monotonically to obtain its sharp δ interval. In particular, if `|y|<=η` and the admissible δ domain includes zero, then the sharp allowed δ range is the intersection of the physical domain with `[φ⁻¹(-η),φ⁻¹(η)]`; it is generally asymmetric because φ is convex. A simpler norm bound is `|δ|<=η/m_-` whenever the whole admissible segment between 0 and δ has derivative at least m_->0. This bound is rigorous but can be looser than endpoint inversion.

## Network inversion, rank and share-difference bound

Let `S` be the n×k matrix of k independently calibrated zero-sum transfer vectors as columns (`1ᵀS=0`). Each column signal gives `δ_j=s_jᵀb`; after scalar inversion, the exact vector is `δ=Sᵀb`. With error intervals, let `D_j` be the inverse interval per signal. Compatibility is exactly that there exists b in its declared share domain (for this plan, `[0,1]^n`) such that `Sᵀb∈D_1×...×D_k`; this is a finite linear feasibility problem once the inverse intervals are computed.

Only differences orthogonal to the common-share direction can be recovered: `Sᵀ1=0`. Let `Π=I-11ᵀ/n`. If `rank(S)=n-1`, define `σ_+(S)` as the smallest nonzero singular value. Then for exact recovered δ,

`||b-mean(b)1||₂ = ||Πb||₂ <= ||δ||₂/σ_+(S)`.

The constant is sharp: a right singular direction of Sᵀ attaining σ_+ realizes equality before applying share-box clipping. With intervals centered at zero with half-widths η_j, suppose each forward signal φ_j has derivative lower bound m_j>0 throughout the segment from zero to any feasible δ_j. Then `|δ_j|<=η_j/m_j`, and

`||b-mean(b)1||₂ <= (sum_j (η_j/m_j)^2)^(1/2)/σ_+(S)`.

For equality at nonzero δ, a corner with every |δ_j|=η_j/m_j must lie in the least positive left singular subspace of Sᵀ and have an admissible preimage in the share box. It must also meet the original signal constraints. In fact, for finite nonzero momentum the strictly increasing forward slope makes the scalar bound strict for any nonzero δ_j. Thus the combined enclosure need not be attainable even when the relaxed box is aligned. [R204/F04](../R204/F04.md) corrects the former inverse-derivative wording and separates the two sharpness claims. More generally, nonzero interval centers use their largest absolute inverse endpoints in place of η_j/m_j.

If `rank(S)<n-1`, `ker(Sᵀ)` contains nonconstant share differences, so even exact zero signals do not imply common shares. If `rank(S)=n-1`, zero signals imply b is common, but its common value is still undetermined. With p=0 all signals vanish regardless of rank and share vector. A single reaction such as `(-2,1,1)` gives rank one for n=3 and cannot by itself establish equality of all three shares. Two independent reactions, for example `(-1,1,0)` and `(0,-1,1)`, have rank two and span the full zero-sum plane.

The source note's special identical-transfer conclusion follows as the zero-signal, rank n−1 case. Availability of these same transfers as independent probes remains an experimental premise. If the share labels are defined by the transfer signal itself, the test is circular.

## Verification and limitations

Run `.venv/bin/python experiments/R71/network_check.py`. SymPy verifies the direct transfer identity, exact inverse, derivative and norm inequality. A 50-digit mpmath check evaluates forward/inverse round trips, finite-interval derivative bounds, and the SVD constant for a rank-two network. Checks use normalized units and exact algebra where possible. They verify the conditional model only; they do not justify its conserved-share Hamiltonian, the existence of identical transfers, or a physical clock interpretation. No literature-priority claim is made beyond review of the pinned source passage.
