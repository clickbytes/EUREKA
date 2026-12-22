# R163 · Arm 5: low moments of translated cap records

## Cap scalar and conventions

For one fixed direction \(\mathbf n\), let \(x_n=\mathbf n\cdot\mathbf x\), \(\beta\) be signed and dimensionless, and let the selected cap occupy a fixed compact region \(V\) in the common rest frame. With the R160 sign convention,

\[
\mathcal A(\beta,s)=Y/r
=\int_V\left[u(s-\beta x_n/c,\mathbf x)+\frac{\beta}{c}S_n(s-\beta x_n/c,\mathbf x)\right]dV.
\]

Here (u) is J/m³, (\mathbf S) is W/m², and (s) is the cap center time in seconds. Define the bulk energy source density (q=\partial_su+\nabla\cdot\mathbf S) (W/m³), and take the outward normal on \(\partial V\). Differentiation at zero tilt is permitted for smooth fields on compact support.

## Lowest accessible moments

At zero tilt \(\mathcal A(0,s)=U(s)=\int_Vu(s,\mathbf x)dV\). Its center-time derivative is the source monopole minus outward power:

\[
\partial_s\mathcal A(0,s)
=\int_V q\,dV-\oint_{\partial V}\mathbf S\cdot\mathbf n_{out}\,dA.
\]

The first directional tilt derivative is

\[
\partial_\beta\mathcal A(0,s)
=\frac1c\int_V(S_n-x_n\partial_su)dV
=\frac1c\left[\oint_{\partial V}x_n\mathbf S\cdot\mathbf n_{out}\,dA-\int_Vx_nq\,dV\right].
\]

The second equality follows from \(\nabla\cdot(x_n\mathbf S)=S_n+x_n\nabla\cdot\mathbf S\). Thus a directly measured tilt slope gives the negative first spatial moment of the bulk source, plus a weighted side-flux moment. If the boundary is closed to energy flux, it gives \(-c^{-1}\int x_nq\,dV\). An independently recorded boundary term can also be subtracted. This is an operational finite summary: it tests source imbalance between the two sides of the selected region without reconstructing the full spacetime source. It is not a canonical-momentum measurement.

For an open set of directions, the vector of these slopes yields the source dipole \(\int_V\mathbf xq\,dV\) if the vector boundary moment is zero or measured. At rest the tilt derivative is a local derivative in the dimensionless boost parameter; the monopole derivative needs time-resolved zero-tilt records. If (q=0) and side flux vanishes, both derivatives vanish, although a nonzero stationary energy (U(s)=U_0) remains. Neither derivative determines that steady integration constant; it must be measured as a baseline. No analytic continuation from finitely many nonzero tilts is used.

## Direct finite-difference observable and noise

If a direct derivative channel is unavailable, the signed pair at \(\pm h\) gives

\[
D_h=\frac{\mathcal A(h,s)-\mathcal A(-h,s)}{2h}.
\]

For a fixed direction and \(|\partial_\beta^3\mathcal A|\le K\) on \([-h,h]\), Taylor's theorem gives \(|D_h-\partial_\beta\mathcal A(0,s)|\le Kh^2/6\). If each ordinate has independent bounded error \(|e_\pm|\le\epsilon\) J, the additional worst-case error is \(\epsilon/|h|\) J; if instead the same additive zero is shared by the pair, it cancels exactly. Thus reducing tilt suppresses the truncation term quadratically but amplifies independent ordinate noise as \(1/|h|\). Without a third-derivative bound there is no certified finite-h truncation error. The exact low-tilt slope remains the moment identity above.

The Taylor coefficient is physically dimensioned correctly: \(\partial_\beta\mathcal A\) has units J, as does \(c^{-1}\int x_nq\,dV\). For a Taylor expansion \(\mathcal A=A_0+D\beta+O(\beta^2)\), the paired central difference returns (D) exactly in the linear control. If a third derivative bound (K) is stated in joules (since \(\beta\) is dimensionless), the remainder (Kh^2/6) is also J.

## Exact check and limitations

Run `.venv/bin/python experiments/R163/moment.py`. The script checks the integration-by-parts identity symbolically and the exact central-difference constants. The observable requires smooth fields and a fixed region; the source dipole is not isolated from side flux without a boundary condition or measurement. The arguments concern an open selected tensor and unrestricted local exchange, not an isolated closed whole, a constitutive model, or empirical clock data. This arm adds no such assumptions.
