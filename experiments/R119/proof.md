# R119 proof · finite grid feasibility

## Premises

Let $0=\beta_0<\cdots<\beta_n<1$, $h_i=\beta_{i+1}-\beta_i>0$, and exact normalized momenta $0=z_0<z_1<\cdots<z_n$. The stipulated model is
\[
 R(0)=1,\qquad R'(\beta)=-kz(\beta),\qquad 0<k\le1,
\]
where $z$ is continuous and strictly increasing through the measured points. Rates and momenta are dimensionless. One body and one frame are fixed. There is no prescribed dispersion or exact derivative sample.

## T01 · Exact secants and sharp feasibility

For cell $i$, define the observed average drop $q_i=(R_i-R_{i+1})/h_i$. The fundamental theorem gives
\[
 q_i=k\,\frac1{h_i}\int_{\beta_i}^{\beta_{i+1}}z(\beta)\,d\beta,
 \qquad kz_i<q_i<kz_{i+1}.
\]
Strictness follows from a continuous strictly increasing profile and positive cell width. Thus each cell requires $k>q_i/z_{i+1}$ and, when $z_i>0$, $k<q_i/z_i$. Since $z_0=0$, the first cell supplies no finite upper bound. These individual conditions are necessary but, for noisy rate boxes, checking only adjacent cells can miss a conflict at a shared reading.

For any contiguous block of cells $i,\ldots,j-1$, put
\[
 L_{ij}=\sum_{r=i}^{j-1}h_rz_r,\qquad U_{ij}=\sum_{r=i}^{j-1}h_rz_{r+1}.
\]
Then $kL_{ij}<R_i-R_j<kU_{ij}$. If exact rate readings are intervals $[l_i,u_i]$ (a point is a zero-width interval), existence of a single compatible reading vector and profile is equivalent to all contiguous endpoint conditions
\[
 u_i-l_j>kL_{ij},\qquad l_i-u_j<kU_{ij}\quad(0\le i<j\le n).
\]
For sufficiency, write node intervals $s_i=1-R_i\in[a_i,b_i]=[1-u_i,1-l_i]$ and edge intervals $s_{i+1}-s_i\in(L_i,U_i)=(kh_iz_i,kh_iz_{i+1})$. Recursively form the reachable interval
\[
S_0=[a_0,b_0],\qquad S_{i+1}=[a_{i+1},b_{i+1}]\cap\bigl(S_i+(L_i,U_i)\bigr),
\]
tracking open or closed endpoints. Each step is an interval intersection, so the recursion is exact. Equivalently, in the chain difference-constraint graph, any simple cycle involving the source and two distinct nodes consists of one interval-bound edge, a contiguous chain path, and the opposite interval-bound edge; its nonnegative-cycle condition is exactly one of the displayed endpoint inequalities. Out-and-back adjacent two-edge cycles have strictly positive slack because $U_i>L_i$, and same-node box cycles are valid by construction since $a_i\le b_i$. Thus the displayed conditions are necessary and sufficient and preserve a single value at each interior node.

For $U_{ij}>0$, the lower share bound is $k>(l_i-u_j)/U_{ij}$; for $L_{ij}>0$, the upper bound is $k<(u_i-l_j)/L_{ij}$. Let
\[
 k_- =\max\!\left(0,\max_{i<j}\frac{l_i-u_j}{U_{ij}}\right),\qquad
 k_+^{\rm data}=\min_{i<j:L_{ij}>0}\frac{u_i-l_j}{L_{ij}}.
\]
If $L_{ij}=0$, also require $u_i-l_j>0$; if $U_{ij}=0$, require $l_i-u_j<0$. Otherwise the feasible set is empty. With $k_+=\min(1,k_+^{\rm data})$, feasibility requires $k_-<k_+$. The lower endpoint is open. The upper endpoint $1$ is included exactly when $k_+^{\rm data}>1$ (or there is no data upper bound); all finite data upper bounds are strict. This gives sharp empty, open, and half-closed cases.

## T02 · Admissible interpolation

For exact data and any $k$ in the feasible interval, every desired cell mean $m_i=(R_i-R_{i+1})/(kh_i)$ lies strictly between $z_i$ and $z_{i+1}$. Set $t=(\beta-\beta_i)/h_i$, $a_i=(z_{i+1}-z_i)/(m_i-z_i)-1>0$, and
\[
z(\beta)=z_i+(z_{i+1}-z_i)t^{a_i}.
\]
This is continuous and strictly increasing on the cell, matches both endpoint momenta, and has mean $z_i+(z_{i+1}-z_i)/(a_i+1)=m_i$. Joining cells gives a global continuous strictly increasing $z(\beta)$; integrating $R'=-kz$ reproduces all nodes. For noisy boxes, first select one shared node value per box by the chain recursion and use the same construction. No unique interpolation between nodes follows.

## T03 · Noisy projection and shared-node control

With independent bounded rate errors and exact momenta, use each box $[l_i,u_i]$ directly in all contiguous inequalities above. This is an exact projection onto the share interval, not an error-bar enlargement applied independently to each secant. A concrete false-certainty control is
\[
\beta=(0,0.4,0.8),\quad z=(0,1,2),\quad
[l_i,u_i]=([1,1],[0.95,1.30],[0.90,0.90]).
\]
At $k=0.5$, the first cell can use drop $0.04\in(0,0.2)$ and the second can independently use drop $0.30\in(0.2,0.4)$; the choices require different values of the shared middle rate. The whole-block maximum endpoint drop is only $1-0.90=0.10$, while its summed strict lower increment is $0.5(0.4\cdot0+0.4\cdot1)=0.20$. Thus $k=0.5$ is infeasible. Adjacent-only checks admit $k=0.5$; the chain test does not. This is a synthetic error-box control, not a measured record.

## T04 · One extra sample in a finite design class

Use only a rest reading and one added sample. The finite design candidates are $\beta_*\in\{0.5,0.6,0.7\}$, with exact momentum calibration $z_*=2.5\beta_*$ at the sampled speed only. The profile between rest and that sample is otherwise any continuous strictly increasing function. Compare the finite nominal readings $\widehat R_*=1-0.625\beta_*^2$ with independent error $e=0.005$. The one-cell chain constraints give the conditional posterior interval
\[
k\in\left(\frac{1-\widehat R_*-e}{\beta_*z_*},1\right],
\]
provided its lower endpoint is positive. Its widths for the three realized nominal boxes are $0.758$, $0.7555556$, and $0.7540816$. Under the declared loss “posterior interval width after this nominal reading,” select $\beta_*=0.7$. The widths remain close to the full unit range; a single rate reading leaves most shares feasible. This finite comparison is conditional on the nominal controls and is not a universal optimal-design claim.

## T05 · Rest, redundancy, and incompatibility

At rest $R_0=1$ for every $k$, so a rest-only record does not identify a share. A single positive-speed cell can still give a range, e.g. $\beta=(0,0.4)$, $z=(0,1)$, $R=(1,0.9)$ permits $(0.25,1]$. A consistent redundant sample preserves feasibility but can narrow the range. Exact rates $R=(1,0.99,0.98)$ on the two-cell $(\beta,z)$ grid used above are incompatible: the first cell requires $k>0.025$ and the second $k<0.025$. Equal lower and upper thresholds do not permit a boundary value because both increment inequalities are strict. For noisy data, incompatibility means no $k\in(0,1]$ and no single set of box values satisfy all contiguous constraints; a locally plausible adjacent secant is insufficient.

## Scope

All statements are conditional on the stipulated response derivative, exact momentum calibration, increasing profile, and declared independent error boxes. Examples are finite synthetic controls. They do not establish an observed dispersion, clock share, or universal calibration protocol.
