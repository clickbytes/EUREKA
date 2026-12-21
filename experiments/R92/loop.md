# R92 T05 · Finite energy-transfer and velocity loop

Frozen plan 01bed4a. Let a differentiable energy H(p,U) give v=H_p, R=H_U. In SI v dp and R dU both have energy units. The measured oriented rectangle sum is

C = integral_p1^p2 v(p,U1)dp + integral_U1^U2 R(p2,U)dU − integral_p1^p2 v(p,U2)dp − integral_U1^U2 R(p1,U)dU.

For exact gradients of a common Hamiltonian, each term is an endpoint difference and C=0. By integration by parts C=double integral (R_p−v_U) dp dU with the stated orientation. It tests a finite domain using independently calibrated quantities, extending P024/F04. If v errors bounded by eps_v over both horizontal integrals and R errors by eps_R over both vertical integrals, |delta C|<=2 eps_v |p2−p1|+2 eps_R |U2−U1|. With only endpoint samples and no interpolation regularity, the integrals cannot be reconstructed uniquely. A scalar phase clock supplies R secants only under the same operational phase/transfer calibration, unwrapped phase and common parameter convention.

## Two hybrid comparison arms

For root Hamiltonian H_s=E(U,p)=sqrt(U²+c²p²), v_s=c²p/E, R_s=U/E. First use the conditional hybrid of P024/F04 with R_h=b+(1−b)U/E, same U appearing in both rate and velocity, 0<b<=1. At p1=0,p2=P>0,U2>U1>0, the horizontal pieces use H_s and the vertical pieces use R_h. Direct integration yields

C_h=b[(U2−U1)−(E(U2,P)−E(U1,P))]>0,

because E_U<1 at P>0. Equivalently R_h,p−v_s,U=b c²pU/E³>0. The loop vanishes for b=0 or zero side length and has the opposite sign when traversed in reverse. The observed hybrid can therefore not arise from one differentiable Hamiltonian under the stated calibrated p,U coordinates on the rectangle. This is a hypothetical cross-pair, not the native D1-065 pair.

Second use the actual affine source model H_a=b(U−U0)+sqrt(M²+c²p²), M=(1−b)U+b U0, at fixed positive U0 and U>U0. Its native velocity v_a and native rate R_a satisfy exact integrability. Combining v_s with R_a instead gives loop C_a=[H_a(P,U2)−H_a(P,U1)]−[E(U2,P)−E(U1,P)]. This too need not vanish, but it does not have the same universal sign as C_h. At large P, the difference tends to b(U2−U1)>0. At small P with U≫U0 and 0<b<1, the leading term of R_a−R_s is (cP)²[1/U²−(1−b)/M²]/2, negative when M²<(1−b)U². Thus the actual affine hybrid has positive and negative witnesses depending on domain. Native Hamiltonians remain consistent. This distinction prevents a proof about a calibration substitution from being attributed to the source dispersion itself.

Use U0=1,U1=10,U2=20,b=1/2,c=1 for dimensionless numerical controls, P=.01 and 1000. Both satisfy M>0. Direct integrated derivatives and endpoint formulas agree at 60 digits; sign changes across the chosen examples. A nonzero measured loop beyond deterministic error bounds would reject common-H integrability within the calibrated rectangle, subject to complete measurement of energy transfers and momentum paths. Physical time-dependent forcing, omitted internal variables or inconsistent chart definitions are other model explanations requiring independent controls.
