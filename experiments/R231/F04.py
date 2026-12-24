"""R231/F04: dimensional analysis of the constants in the remaining premises."""
import sympy as sp

def main():
    # exponents of M, L, T, Theta
    dim = {"c": (0, 1, -1, 0), "hbar": (1, 2, -1, 0), "G": (-1, 3, -2, 0),
           "Lam": (0, -2, 0, 0), "kB": (1, 2, -2, -1)}
    for n in range(1, 6):
        names = list(dim) + [f"m{i}" for i in range(n)]
        mat = sp.Matrix([dim.get(s, (1, 0, 0, 0)) for s in names]).T
        assert mat.rank() == 4 and len(names) - mat.rank() == n + 1
    mat = sp.Matrix([dim[s] for s in ("c", "hbar", "G", "Lam")]).T
    ns = mat.nullspace()
    assert len(ns) == 1 and list(ns[0] / ns[0][3]) == [-3, 1, 1, 1]  # hbar G Lambda / c^3
    assert sp.Matrix([dim[s] for s in ("c", "hbar", "kB")]).T.rank() == 3
    print("PASS F04")

if __name__ == "__main__":
    main()
