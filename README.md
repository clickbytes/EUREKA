# EUREKA

**Exploratory Unified Research Engine for Knowledge Advancement**

*What else follows from what we already know?*

EUREKA compares physical models one assumption at a time. Every paper ends with the equations each model actually supports, the conditions under which they hold and the first measurable difference, if one exists.

[Start the next session](HANDOFF.md) · [Research protocol](METHODOLOGY.md) · [Paper queue](ROADMAP.md) · [Mathematical atlas](atlas/README.md) · [Related labs](docs/INTEGRATIONS.md)

## First working paper

[**P001 · Mass, energy and motion**](papers/P001/paper.pdf) · [LaTeX](papers/P001/paper.tex) · [Equation sheet](papers/P001/final-equations.png) · [Vector sheet](papers/P001/final-equations.svg) · [Registry](papers/P001/registry.json)

Can we reconstruct Einstein's energy law from Newton's low-momentum limit and a maximum speed? Two candidate energies share both properties. At fixed rest energy and matched inertial mass their first difference is

$$H_L-H_R=\frac{p^4}{24m^3c^2}+O\left(\frac{p^6}{m^5c^4}\right).$$

That difference disproves uniqueness under these premises. It says nothing against the experimental success of relativity. A separate example changes the energy zero without changing free motion. The paper explains how to tell the two cases apart.

<details><summary>View the final formula sheet</summary>

![Final equations for four models and their local comparison](papers/P001/final-equations.png)

</details>

## Reproduce the pilot

Use Python 3.11 or 3.12 with a clean environment. Run from the repository root.

~~~sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python tools/check.py --pins
~~~

On Windows use PowerShell activation via `.\.venv\Scripts\Activate.ps1`. No submodule download is required for these checks. To rebuild the three-page paper and both sheets run `sh tools/render.sh` with Tectonic and Poppler on PATH. The first TeX run may fetch packages.

## How a result travels

```mermaid
flowchart TD
    A[Sources and measured inputs] --> C[Declared premise sets]
    B[Prior equations at pinned revisions] --> C
    C --> D[Derive each model separately]
    D --> E[Compare limits and observables]
    E --> F[Independent checks and counterexamples]
    F --> G[Paper and final equations]
    G --> H[Atlas and downstream questions]
```

[SEED-G](https://github.com/clickbytes/SEED-G) maps dependencies. EUREKA runs bounded comparisons and publishes the derivations. [Research hypothesis](HYPOTHESIS.md) explains how to test whether that workflow helps.

**Status** · R00 is a working scaffold. P001 is an exploratory reconstruction using known examples. R01 awaits a frozen plan. No blind rediscovery, general automated discovery engine, peer review or new law is claimed.
