# R374 · Independent challenge to loop reconstruction

2026-12-25 UTC, 02:41. Compared the [plan](PLAN.md), [notes](NOTES.md), [controls](check.py) and [R370](../R370/NOTES.md). Assume positive finite interval slopes in both directions, one stable gain per station, and a common signed axis in the kinematic arm. Every reverse d is the algebraic reciprocal formed from the same pair of slopes. An independently reacquired reverse pair would constitute another observation edge.

## F01–02 · Signal and gain factors

Choose the ray sign q=±1 in one chart. Constancy of st−q x along a pulse gives the interval slope

    Xᵢⱼ = (aⱼ/aᵢ)(1−q bᵢ)/(1−q bⱼ).

The opposite sign for the reverse pulse yields XᵢⱼXⱼᵢ=exp[2q(ηⱼ−ηᵢ)] and Xᵢⱼ/Xⱼᵢ=(aⱼ/aᵢ)²(1−bᵢ²)/(1−bⱼ²). The positive square roots require positive rates and |b|<1. The d sector is independent of q, the D sector retains the propagation sign. For the rational witness the station Doppler factors exp η are 1,2,3. Directed around 1→2→3→1 the observed D are 2,3/2,3. The last edge runs from right to left, so the signed product is 2·(3/2)/3=1. The unsigned product 9 would be a false rejection. For unit a the corresponding d products multiply to (5/4)(4/3)(3/5)=1. Setting station gains proportional to 1/w makes every d unity, leaving each D intact.

## F03 · Completeness and measurement scope

Take logs. For an oriented incidence matrix B with rows indexed by edges and columns by stations, one row contains −1 at the emitter and +1 at the receiver. A positive gain multiplies the original slopes and adds B log κ to log d. The nullspace of B consists of constants on connected components since each row forces equal endpoints. A connected graph has rank V−1, leaving E−V+1 independent cyclic components in edge space. The chord proof supplies a constructive basis. Log D is invariant edge by edge. For each fixed edge Xᵢⱼ=Dᵢⱼ dᵢⱼ and Xⱼᵢ=Dᵢⱼ/dᵢⱼ, so there is no further positive slope variable. A forest loses all d information under this gain action.

One scheduling qualification. For fixed slopes choose the station positions far apart at a common epoch. Use sufficiently short interval differences within propagation windows that preserve the stated order. The inferred slopes themselves are fixed by the data. A graph of ratios alone does not ensure the full set of pulse offsets can be matched.

## F04–05 · Kernel of the triple comparison

The residual log H=ℓ(x)+ℓ(y)−ℓ(x+y) with odd ℓ=ln f gives −6λ at x=y=1 for ℓ(z)=λz³. All linear terms vanish identically. An alternative proof under differentiability would differentiate in y at zero, obtaining ℓ′(x)=ℓ′(0). The stated continuity argument is stronger because it requires less regularity. At z=0 a gain-corrected ratio fixes f(0)=1 and leaves the exponential slope unconstrained. With one pair and two runs at different signed rapidity gaps z₁,z₂, the quantity ln(d₂/d₁)/(z₂−z₁) recovers k for exponential response only if the gain ratio is unchanged. An unknown multiplicative drift r contributes ln r/(z₂−z₁), which can have either sign. Closed paths cannot supply this stability assumption.

02:42 UTC. Positive reciprocal graph algebra and the one-chart restrictions agree. The finite controls establish neither the continuum functional equation nor gain stability. The signed orientation and the calibration premise must accompany any inference.
