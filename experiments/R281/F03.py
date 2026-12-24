"""R281 F03: size of the corrections in terms of compactness."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import EPS, coefficients, G, C, MSUN

k = coefficients()
slope = k["beta"] * k["xi"] / k["om"]            # deficit_GR = slope*C
assert 10.0 < slope < 10.2
Cstar = k["om"] / k["xi"] * EPS * k["x_max"]
assert 1.8e-3 < Cstar < 2.0e-3
assert abs(slope * Cstar - k["beta"] * EPS * k["x_max"]) < 1e-12
assert abs(slope * Cstar - 2 * k["a"] / k["x_max"] ** 2) < 1e-12   # stationary point
sirius = G * 1.018 * MSUN / (0.008098 * 6.957e8 * C**2)
assert 2.6e-4 < sirius < 2.8e-4
assert slope * Cstar > 10 * 2 * EPS              # the 2 eps term is small beside the gravity shift
print("PASS F03: GR deficit=%.2f C; C at maximum %.2e (%.1f per cent); Sirius B C=%.2e"
      % (slope, Cstar, 100 * slope * Cstar, sirius))
