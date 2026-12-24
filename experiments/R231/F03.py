"""R231/F03: conjunction and splitting, checked on truth tables; parameter rank."""
from itertools import product
import sympy as sp

def main():
    k = 3
    worlds = list(product([0, 1], repeat=k + 1))  # (P, q1..qk)
    P = lambda w: w[0] == 1
    models = lambda fs: {w for w in worlds if all(f(w) for f in fs)}
    split = [lambda w, v=v: P(w) or w[1:] != v for v in product([0, 1], repeat=k)]
    assert len(split) == 2**k and models(split) == models([P])
    for i in range(len(split)):
        rest = split[:i] + split[i + 1:]
        assert any(all(f(w) for f in rest) and not split[i](w) for w in worlds)  # independent
    assert models([lambda w: all(f(w) for f in split)]) == models(split)
    assert models(split[1:]) != models([P])  # control: dropping one changes the theory
    a, b, p, q = sp.symbols("a b p q", positive=True)
    obs = sp.Matrix([a * b, a / b, a**2])
    new = obs.subs({a: p * q, b: q}, simultaneous=True)
    assert obs.jacobian([a, b]).rank() == new.jacobian([p, q]).rank() == 2
    print("PASS F03")

if __name__ == "__main__":
    main()
