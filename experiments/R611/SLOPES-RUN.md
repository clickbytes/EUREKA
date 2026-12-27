# R611 slopes: run record

Command (from the repository root):

    .venv/bin/python experiments/R611/slopes_check.py

Python: Python 3.12.16. Exit code: 0.

SHA-256 of slopes_check.py: `05a01b1c2f698f7fb619a26d7bf1bfe7982eeca1ac0fe08a69b61387a8bf9334`

Output:

```
ok   control slope (i) within 20% of 3.2: 3.183
ok   slope (i) with 0.06 eV neutrino as matter: 3.192
ok   slope (i) at shifts of 1 and 2 %: 3.183 3.184
ok   negative control (densities held fixed) is rejected by the control: slope 5.241
ok   slope (ii) d ln r_d / d ln m_e = -1: -1.0000
ok   r_d slope if omega_cb ~ m_e^2 (Omega_m fixed): -1.249
ok   slope (ii) d ln h / d ln m_e with h r_d fixed: 1.000
ok   flat: Omega_m is not fixed along (i): d ln Omega_m = -5.37
ok   curvature for theta* at h slope 1.0: d omega_k/d ln m_e = -0.139
ok   curvature for theta* at h slope 1.5: d omega_k/d ln m_e = -0.107
row | set | slope vs flat LCDM | slope vs same background | width slope
     HC20 P18+BAO(SDSS) | F | 2.71 | 2.71 | 2.43
     SV24 P18+DESI1 | F | 2.48 | 2.48 | 2.24
     SV24 P18+DESI1 +Ok | K | 1.72 | 1.40 | 0.89
     ACT P-ACT-LB | F | 2.40 | 2.40 | 2.48
     ACT P-ACT-LB +Ok | K | 1.84 | - | 1.46
     SPT3G SPT+DESI2 +Ok | K | 1.84 | - | 1.50
     SPT3G CMB-SPA+DESI2 +Ok | K | 2.07 | - | 1.52
     TS25 ACT+DESI2+SN | F | 1.79 | 1.79 | 1.77
     TS25 P-ACT+DESI2+SN | F | 1.98 | 1.98 | 1.91
     Smith CMB-A+DESI2+PP | F | 1.80 | 1.80 | 1.81
     Smith CMB-A+SDSS+PP | F | 2.29 | 2.29 | 2.30
     Smith CMB-A+DESI2 | F | 1.83 | 1.83 | 1.83
     WC2 CMB+DESI2+SN | F | 1.85 | 1.85 | 1.93
     WC2 CMB+DESI2+SN +Ok | K | - | - | 1.54
     WC2 CMB+DESI2+SN +w0wa | W | - | - | -
     Cheng CMB+DESI2 | F | 1.53 | 1.53 | 1.52
     Cheng CMB+DESI2+SN | F | 1.53 | 1.53 | 1.44
     Cheng SPA+DESI2 | F | 1.78 | 1.78 | 1.73
     Cheng SPA+DESI2+SN | F | 1.74 | 1.74 | 1.64
     Cheng CMB+DESI2 +Ok | K | 1.48 | - | 1.29
     Cheng CMB+DESI2+SN +Ok | K | 1.75 | - | 1.35
     Cheng SPA+DESI2 +Ok | K | 1.59 | - | 1.34
     Cheng SPA+DESI2+SN +Ok | K | 2.07 | - | 1.34
     range F: n=13 min=1.53 median=1.83 max=2.71
     range K: n=8 min=1.48 median=1.79 max=2.07
     range K same: n=1 min=1.40 median=1.40 max=1.40
     range width F: n=13 min=1.44 median=1.83 max=2.48
     range width K: n=9 min=0.89 median=1.35 max=1.54
ok   flat empirical slopes are positive and below slope (i): max/min = 1.78
ok   plan criterion: flat+curved slopes differ by less than a factor 3: max/min = 1.84
PASS R611 slopes
```
