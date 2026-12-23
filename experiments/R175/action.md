# R175/F02 · Release from rest in a prescribed field

Use the [plan](PLAN.md) and write w = ż for the signed probe speed. The low-speed action extends [STO S3](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 from m(z) to positive m(z,t). The source uses its x as position. Here x = v/L is a ratio. Partial derivatives below hold the other laboratory coordinate fixed.

Vary the path with fixed endpoints in the prescribed background. Integration by parts gives

$$
\delta S=\int \left[m_z(w^2/2-c^2)-\frac{d}{dt}(mw)\right]\delta z\,dt.
$$

Since dm/dt = m_t + w m_z, stationarity implies

$$
m\dot w=-(c^2+w^2/2)m_z-wm_t.
$$

Both terms are forces in newtons. At release w = 0, acceleration is −c² m_z/m in m/s², directed toward decreasing mass. At the same event, subtracting two releases and using F01 gives

$$
\Delta a=-c^2\partial_z\ln(m_A/m_B)=-c^2\mu\,\partial_z\ln x.
$$

The source checks static m and fixed L for its differential example. Here a spatially varying L can contribute common acceleration at fixed x. Equal composition cancels the difference. Spatially uniform m(t) leaves momentum mw constant and a resting body at rest. Constant mass gives uniform motion. The moving equation applies only within the adopted low-speed model.

## Energy boundary

The probe energy in joules is E = w(mw) − ℒ = m(c² + w²/2). Substitution into its total derivative cancels the spatial terms and gives

$$
\frac{dE}{dt}=(c^2-w^2/2)m_t=-\partial_t\mathcal L.
$$

Thus static m conserves E even when kinetic and rest energies change. At rest an increasing local mass increases E at c²m_t watts without producing acceleration from that time derivative. The prescribed background is outside the probe boundary. This balance supplies no dynamics or closed energy ledger for its source.
