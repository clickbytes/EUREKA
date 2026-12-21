"""Deterministic symbolic controls for the P001 positive-energy root."""

ROOT_ID = "P001/F02"


def solve(operation):
    """Run one bounded exact control for the pinned P001 root formula.

    Supported operations are invert, differentiate, integrate, substitute,
    and break. This module deliberately does not read or evaluate the registry.
    """
    import sympy as sp

    z, beta = sp.symbols("z beta", real=True)
    root = sp.sqrt(1 + z**2)

    if operation == "invert":
        speed = sp.diff(root, z)
        inverse = beta / sp.sqrt(1 - beta**2)
        residual = sp.simplify(speed.subs(z, inverse) ** 2 - beta**2)
        if residual != 0:
            raise AssertionError("root speed inverse failed exact substitution")
        return {
            "result": "For the positive-energy root, beta = z/sqrt(1+z^2), so z = beta/sqrt(1-beta^2).",
            "verification": "Exact substitution gives the squared identity (z/sqrt(1+z^2))^2=beta^2; odd monotonicity fixes the matching sign on each branch.",
            "limits": "The inverse requires real |beta|<1; z and beta are dimensionless and the branch is monotone.",
        }

    if operation == "differentiate":
        derivative = sp.diff(root, z)
        if sp.simplify(derivative - z / root) != 0:
            raise AssertionError("root derivative identity failed")
        return {
            "result": "d(sqrt(1+z^2))/dz = z/sqrt(1+z^2).",
            "verification": "SymPy simplifies the derivative residual to exactly zero.",
            "limits": "This is the dimensionless derivative with respect to z; it is odd, vanishes at z=0, and tends to ±1 as z tends to ±infinity.",
        }

    if operation == "integrate":
        derivative = z / root
        primitive = sp.integrate(derivative, z)
        residual = sp.simplify(sp.diff(primitive, z) - derivative)
        anchored = sp.simplify(primitive - primitive.subs(z, 0) - (root - 1))
        if residual != 0 or anchored != 0:
            raise AssertionError("root derivative integration failed")
        return {
            "result": "The anchored integral from 0 to z of t/sqrt(1+t^2) dt is sqrt(1+z^2)-1.",
            "verification": "Differentiating the primitive recovers the integrand, and the anchored endpoint residual is exactly zero.",
            "limits": "The integration variable is dimensionless; this identity fixes the additive constant by the lower limit 0.",
        }

    if operation == "substitute":
        inverse = beta / sp.sqrt(1 - beta**2)
        substituted = sp.simplify(root.subs(z, inverse))
        residual = sp.simplify(substituted**2 - 1 / (1 - beta**2))
        if residual != 0:
            raise AssertionError("root inverse substitution failed")
        return {
            "result": "Substituting z=beta/sqrt(1-beta^2) into the root gives 1/sqrt(1-beta^2).",
            "verification": "The exact squared substitution residual is zero; positivity selects the displayed positive root.",
            "limits": "This relation holds for real |beta|<1 and dimensionless z=pc/U; U and c are positive as specified by P001.",
        }

    if operation == "break":
        law = 1 + sp.log(sp.cosh(z))
        norm_residual = sp.expand_trig(sp.diff(law, z)**2 + (law - z * sp.diff(law, z))**2 - 1)
        series = sp.series(norm_residual, z, 0, 6).removeO().expand()
        coefficient = sp.simplify(series.coeff(z, 4))
        if coefficient != sp.Rational(1, 12):
            raise AssertionError("competing log-cosh law failed the independent series check")
        return {
            "result": "The competing dimensionless law 1+log(cosh(z)) fails the root norm identity: its squared-norm residual has a nonzero z^4 coefficient.",
            "verification": f"Exact series expansion gives coefficient {coefficient} for z^4 in f'(z)^2+(f(z)-z f'(z))^2-1.",
            "limits": "This is a local algebraic counterexample to that identity for the stated law; it does not rule out other models or establish physical truth.",
        }

    raise ValueError("operation must be one of: invert, differentiate, integrate, substitute, break")
