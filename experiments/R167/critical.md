# R167 · A uniform test at the critical aperture

Use R165 with b+D=1, D=cT/(2R)>0 and 0<b<1. Use R166 dimensionless center t∈[−D,D] and y=X/R. Each measurement is a time-weighted integral of the paired A with exact tilt. W, in joules, uniformly bounds the total static dust budget. No rate of change is assumed for the exchanging parts. We test the candidate A(β,t)=H(t)+F(β), F=(B−Jβ²/2)/√(1−β²).

## 1. Joint control, independent of order

Let C_k(cos θ)=cos(kθ). For k≥3 introduce

    P_k(y)=C_k(y)−C_{k−2}(y)−C_k(0)+C_{k−2}(0)=Σ_{j=1}^k p_{kj} y^j.

Its leading coefficient is 2^(k−1) and |P_k|≤4. Using y=cos α,

    P_k'=2(k−1) cos((k−1)α) + 2 cos α sin((k−1)α)/sin α,

so |P_k'|≤4(k−1) even at the endpoints by continuity. The subtraction is essential to this linear derivative bound. A single Chebyshev polynomial has endpoint slope k².

On |t|<D put h_k(t)=(2/π) C_k(t/D)/√(D²−t²), zero elsewhere. Orthogonality kills its moments through degree k−1. Its kth moment is D^k/2^(k−1). Write H_{kj} for its j-fold integral from −∞, with H_{k0}=h_k. All these weights through j=k are integrable and supported on the observation interval. At t=D cos θ,

    H_{k1}=−2 sin(kθ)/(π k).

The identity follows by integrating towards t from −D. We use H_{kj} **as signed weights**, not as probabilities.

At common tilt a, form

    L_k(a)=Σ_{j=1}^k p_{kj} ∫ H_{kj}(t) ∂_a^j A(a,t) dt.

For the candidate, the lower weights integrate to zero by the missing moments. Integrating a monomial against h_k shows ∫H_{kk}=(−D)^k/[2^(k−1) k!]. Hence L_k(a)=(−D)^k F^(k)(a)/k!. For any allowed split R166's transfer of derivatives gives

    L_k(a)=∫ dV ∫ dt [ h_k(t) P_k(y) u_a(t,x) + H_{k1}(t) P'_k(y) f_a(t,x) ].

Here u_a,f_a are the reflected and sheared fields of R165. At a fixed location the first term is a cosine coefficient of u_a(D cos θ,x) times P_k(y). The second is a sine coefficient of sin θ f_a(D cos θ,x) times −D P'_k(y)/k, in both cases with normalization 2/π. Bessel's inequality bounds the sequence norm of these unmultiplied coefficients by √2 w and √2 w/4 respectively. Applying the triangle inequality first in sequence space and then to the spatial integral gives the uniform bound

    (Σ_{k≥3} |L_k(a)|²)^(1/2) ≤ √2 (4+D) W.

One can prove the bound on finite partial sums and take the increasing limit. No bounds on field derivatives or on the concentration of w near the wall enter.

## 2. Why generic coefficients fail at equality

Suppose B≠J/2. For complex z with |z|<1 let G(z)=F(b+Dz), using the branch positive on the real segment. The Taylor coefficients at zero are the candidate L_k(b) up to sign. If they were square summable, the mean square of G on every circle |z|=ρ<1 would be uniformly bounded, by integrating its convergent series and using orthogonality. Yet near z=1,

    |G(z)|² ≥ C/|1−z|

for a fixed C>0, since 1−(b+Dz)²=D(1−z)(1+b+Dz) and the numerator tends to a nonzero constant. The circle integral diverges at least logarithmically as ρ approaches one, by |1−ρ exp(iθ)|≤1−ρ+|θ| near θ=0. Removing the first three coefficients cannot repair this. Thus a finite partial norm already exceeds the split bound by a positive amount. By continuity of that finite candidate vector, this works at a nearby accessible a<b as well. This includes compensated B=J≠0 and a pure nonzero B with J=0.

If B=J/2, then F=(J/2)√(1−β²), bounded on the image disk. Its coefficients are square summable by the same circle calculation. A failed exclusion is not an existence proof. See closure.md for the two-channel construction.

## 3. Finite, bounded-error weights

Use backward differences of step η>0 at a as in R166. The j-th difference quotient is an average of j-th derivatives at shifts σ of magnitude at most jη. Moving those derivatives onto H_{kj} gives h_k and H_{k1}. In the spatial expression for each j, change time variables so the sampled fields are evaluated at a. The shift in a time weight is at most jη because |y|≤1. The factor u_a also changes by σ f_a, in addition to its translated argument. Consequently a uniform bias bound for each L_k is

    W Σ_j |p_{kj}| [ω(h_k,jη) + (jη/4)||h_k||₁ + (j/4)ω(H_{k1},jη)],

where ω(h,d)=sup_{|z|≤d} ||h(·+z)−h||₁ with zero extension. Integrable weights are continuous under translation in L¹, even with the integrable endpoint singularities here. The finite sum tends to zero. The smooth candidate also converges under the same differences. This avoids any assumption of a uniform bound on the time derivatives of a competing split.

For absolute errors ε on integrals normalized by the L¹ norm of each weight H_{kj}, add ε Σ_j |p_{kj}| ||H_{kj}||₁ (2/η)^j to the k-th radius. The sum is finite for fixed η. Use the Euclidean norms of the bias and error vectors. Fix the finite orders first, then a small positive step, then a positive tolerance so that these perturbations on both explanations are smaller in sum than the partial-norm gap. A shared tilt-independent baseline cancels. Speed uncertainty and computational practicality are separate questions. The singular h_k appears in the proof. Only its bounded primitives H_{kj}, j≥1, enter the actual time integrals. A finite set of instantaneous samples need not approximate them uniformly.
