# Analytical transformations

## What the engine proves

Take a finite positive monomial model in fixed coherent units. Every row states $\prod_j x_j^{a_{ij}}=q_i$ with $q_i$ a positive rational. All variables are strictly positive. Signed branches, zeros, inequalities, offsets and sums require a separate model. The registry checks that every product has zero net SI dimension. The variable description supplies the dimensions, so an incorrectly declared unit remains a review concern.

In the logarithms of **numerical values in those fixed units**, each equation is linear. Append unit rows for exactly known variables. Write the resulting matrix as $A$. Require consistent readings. Internal consistency of the laws is equivalent to $\prod q_i^{v_i}=1$ for every integer-scaled basis vector of the left nullspace of the law matrix. This follows by the column-space criterion for $\log q$. Reading compatibility remains explicit since the command takes the names of the known coordinates, without their values.

For target $j$, if $A^T w=e_j$, exponentiating gives $x_j=\prod_i q_i^{w_i}$ where the appended right sides are the supplied quantities. The engine verifies the certificate and gives one derivation. It need not use the fewest assumptions. If no such $w$ exists, some null vector $d$ has $d_j\ne0$. Clear denominators. From any solution $x$ and dimensionless $t>0$, $t\ne1$, the solution $x_i t^{d_i}$ preserves all equations and readings and changes the target. This is an analytical witness. Additional domain constraints can invalidate it. Fixed constants must be listed as known. Single-equation deletion tests identifiability after each omission, not a simultaneous minimal basis.

## Scope by operation

| Operation | Implemented scope |
|---|---|
| OP01, OP09 | Positive monomial isolation and exact identification |
| OP02, OP03 | Explicit clock substitution and elimination by integer powers |
| OP04 | Factor extraction inside OP14 only, no general factorization command |
| OP05 | Partial derivatives of a recovered monomial and explicit clock derivatives |
| OP06, OP07, OP11 | B04 reviewed examples for the ramp integral, cap series and endpoint limit. Additional clock controls use explicit expressions. |
| OP08 | Zero-dimension products checked on the declared base vectors |
| OP10 | Research proposal only. No automatic generalization |
| OP12, OP13, OP16 | Exact scaling symmetries, deletion of one equation and constructive nonidentifiability |
| OP14 | Search one elimination followed by one factor substitution. |
| OP15 | Manual bridges only. Cross-field identification of symbols requires review. |

A role assignment or operation label does not certify a proof. Two formulas sharing a symbol can use different systems. The [registry](../formulas/registry.json) uses one declared meaning per symbol. Separate other meanings before importing them. Registry expressions from papers remain inert display data.
