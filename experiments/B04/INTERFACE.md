# B04 family contract

Write one module at tools/families/NAME.py. Import sympy as s. Expose RECIPES, a list of dicts with exactly these keys.

- key (globally unique lowercase ASCII name prefixed by family and dot, e.g. energy.velocity)
- inputs (list of real fully-qualified equation IDs, first is primary, all comparison operands explicit)
- operation (one of invert, differentiate, integrate, substitute, break, eliminate, normalize, expand, limit, dual, dimensions, bound, remove, propagate, map)
- units, domain, fixed, boundary, claim, limits (all nonempty English strings)
- compute (zero-argument function returning a pair consisting of a SymPy Basic expression for the result, and a nonempty dict of named SymPy scalar residuals expected to simplify to zero. Use a SymPy Tuple if multiple results. Do not return floating approximations or Boolean assertions. For inequalities check an explicit algebraic certificate or witness and state what remains analytical.)

An individual mapping may cover part of a formula. Use unique primary IDs for ten recipes. Use one or more explicit secondary inputs wherever a comparison is made. For operations substitute or map require at least two distinct IDs. Order the first five as one linked chain. Shared symbols should have clear assumptions, reuse local functions. Prefer concise, readable code. Module import must not perform expensive work. No eval, exec or sympify of strings, dynamic imports, registry execution, or CLI code. Each family has a small independent control script experiments/B04/NAME_check.py, executed from root with .venv/bin/python. Add root/tools to sys.path in script and import from families.NAME. Check controls independently of the residuals, plus examples of forbidden use. Coordinator supplies CLI, digest manifest, generic runner, audit, timing and documentation. No agent commits.
