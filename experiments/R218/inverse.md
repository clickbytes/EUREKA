# R218/F04 · Exact reconstruction from charge-odd acceleration vectors

[Frozen plan](PLAN.md) · STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2, S3 and T3. The starting force law extends the positive mass action of [R177/F03](../R177/force.md) by the stipulated minimal electromagnetic interaction. This result uses a single event and a single orthonormal rest laboratory, prescribed shared electric field E, matched mass profiles and velocities for each opposite-charge pair, and passive point test bodies. Each designated first member carries known signed charge q_i and its matched second member carries -q_i. The sign of q_i is retained throughout. Neither the absolute electric field magnitude nor the common mass scale is assumed calibrated.

Let z=v/Lambda>0, Lambda>0 in kg, p_i(z)=a_i+b_i z>0 and m_i=Lambda p_i(z). Rows (a_i,b_i) are known, nonnegative, nonzero and dimensionless. By [the plan](PLAN.md), the charge-odd half difference of rest accelerations, in m/s², is

```text
d_i=(A_{i,+}-A_{i,-})/2=q_i E/m_i.
```

The following test is necessary and sufficient for an exact odd vector table under this model.

## Field and charge branches

- For q_i=0 the required d_i is zero. Reject a nonzero neutral odd channel. Neutral rows then impose no restriction on E or z.
- If there is no nonzero charge, any z>0, Lambda>0 and shared E are allowed after the zero checks. The nonzero-field arm is not excluded.
- If at least one charge is nonzero and all charged odd vectors are zero, E must vanish. Then every z>0 and Lambda>0 is allowed. This branch is excluded when E is independently known nonzero.
- For nonzero charges define y_i=d_i/q_i, in m s^-2 C^-1. If at least one y_i is nonzero, every charged y_i must be nonzero and point along the same oriented ray because m_i>0. Reject mixed zero and nonzero charged channels, nonparallel vectors and opposite orientation after division by signed charge.

## Relative mass test for the nonzero field

Choose a charged reference j. The directional condition is equivalent to requiring

```text
rho_i=(y_j · y_j)/(y_i · y_j)>0,
y_i=y_j/rho_i.
```

First require y_i·y_j>0. Then test the displayed vector equality exactly. The reference gives rho_j=1. These dimensionless numbers are the mass ratios m_i/m_j. The ratio set must admit a common z:

```text
rho_i = p_i(z)/p_j(z)
A_i + B_i z = 0,
A_i = a_i-rho_i a_j,
B_i = b_i-rho_i b_j.
```

If B_i=0, require A_i=0. If B_i differs from zero, its candidate z=-A_i/B_i must be finite and strictly positive. All such candidates must be the same z. If every equation has both coefficients zero, z is free. This happens precisely when each charged row is a positive multiple of the reference row by its observed rho_i. The direction condition alone is insufficient with two-scale composition calibration.

This also gives the branches for proportional and pure response rows. Proportional rows (a_i,b_i)=k(a_j,b_j), k>0, always require rho_i=k. An attempted different rho_i would force p_j(z)=0, impossible on z>0. Nonproportional rows yield at most one finite inverse because d(p_i/p_j)/dz=(b_i a_j-a_i b_j)/p_j² is nonzero. Its range is the open interval between z=0 and z→infinity limits, using extended endpoints where the reference is pure. Equality to a finite limiting endpoint is excluded. In particular with a pure-Lambda reference (1,0) and pure-v row (0,1), rho_i=z; with the roles reversed, rho_i=1/z. No division by a zero coefficient of a pure row is necessary in the linear test. A single charged row has no independent mass-ratio contrast.

## Sufficiency and scale ambiguity

If the test admits z, choose any Lambda>0 and put v=Lambda z. Set

```text
E = Lambda p_j(z) y_j.
```

Then q_i E/[Lambda p_i(z)]=q_i y_j/rho_i=d_i for every charged row. Neutral odd channels vanish. Choosing E=0 reconstructs the zero-field branch. In the entirely neutral branch E is unconstrained. This is a raw odd-vector reconstruction, including signed charges. For a realization with only these odd vectors specified, take both mass fields constant near the event and choose the uniform rest electric field E from the reconstructed vector. The actual matched release accelerations are then A_{i,+}=d_i and A_{i,-}=-d_i. If the measured full acceleration pairs are also supplied, their means must obey the scalar mass-gradient model independently. In the flat rest laboratory these means are

```text
M_i = -c² [grad ln Lambda + f_i grad ln z],
f_i=b_i z/p_i(z).
```

The mean vectors must admit common three-component gradients at the same z. Such gradients can be realized locally by exponential positive mass-scale fields. This extra condition belongs to the even-channel comparison; compatibility of the odd vectors alone does not certify it. No Maxwell source equation is imposed here.

A change Lambda→s Lambda, v→s v and E→s E with positive constant s preserves every odd vector. Thus even a uniquely determined z leaves an absolute scale freedom. If z is determined, independently calibrating the nonzero electric field magnitude or one mass fixes Lambda and v. If z is free, it fixes the charged masses only. For example, take rows (1,2) and (2,4), unit charges, odd components (2,1) along one direction and |E|=30 N/C. Both (Lambda,z)=(5 kg,1) and (3 kg,2) give Lambda(1+2z)=15 kg and reproduce the data, with v=5 kg and 6 kg. Field direction in the nonzero branch is fixed by the charged y_i. The relative scaling need not persist across other events if independent field dynamics are later imposed.

## Exact signed-charge witness and obstruction

Take calibrated rows (1,0),(0,1),(1,2),(3,1), charges (2,-3,5,0) C, Lambda=2 kg and z=3/2. Then m=(2,3,8,9) kg and E=(6,-2,4) N/C. The odd vectors in m/s² are

```text
d_0 = (6,-2,4)
d_1 = (-6,2,-4)
d_2 = (15/4,-5/4,5/2)
d_3 = (0,0,0).
```

Although d_1 reverses direction, y_1=d_1/q_1 has the same oriented ray as y_0. The inferred rho_1=3/2 and rho_2=4 determine z=3/2 consistently. Doubling both mass scales and E reproduces every raw odd vector. Changing only d_2 to 5/4 times its value preserves direction but changes rho_2 to 16/5, incompatible with 1+2z=4. Reversing only the charged y_1, perturbing it transversely, introducing a mixed zero charged channel, or creating a nonzero neutral channel each fails a different requirement. The regression also checks independent pure rows, prohibited endpoint candidates, proportional rows, single charged rows, all-neutral and zero-field branches.

Replay `.venv/bin/python experiments/R218/inverse.py`.
