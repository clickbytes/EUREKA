# R103 · Proper-time moment boundary and stability

Five targets from P017/F03 and P019, prompted by R102 band instability and B02 priorities. Normalized time probability on speed u=v/c in [0,B], 0<B<1. Fixed mean m1 and second moment m2, estimand E sqrt(1-u²). P017 known controls. Read pinned time-matters and related SIRA inverse methodology. Dimensionless except multiply by T. No clock coupling beyond proper time. Exact proof and rational/numeric controls 1e-10; use stable expressions close to B=1. Budget 8 min. 
~~~mermaid
flowchart TD
 A["P017 moment interval"] --> T1["Boundary limits"]
 T1 --> T2["Width scaling at zero variance"]
 T1 --> T3["Width scaling at maximum variance"]
 T2 --> T4["Noisy moment stability"]
 T3 --> T4
 T4 --> T5["Additional moment certificate"]
~~~
T01 derive degenerate moments and equality measures. T02 determine leading width as m2→m1² for fixed interior m1, compare Jensen. T03 asymptotics m2→B m1, include limits. T04 give certified error propagation for bounded moment errors; distinguish fixed B<1 and B→1. T05 show derivative-based error or polynomial enclosure with one additional moment, test explicit pair. Controls fixed speed, endpoints, equal moments and differing history, infeasible moments. No novelty or empirical claim. Registry P054 reserved for R102, P055 R103. Deliver proof, executable checks, complete working paper if verified.
