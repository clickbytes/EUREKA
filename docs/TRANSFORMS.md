# Replay a reviewed transformation

B04 covers 40 distinct primary IDs, ten each in energy, rates, phase and clock. The five linked examples per family are the first five entries in module order. B04 predates the analytical OP taxonomy. Its 15 labels refer to implemented recipes in a closed list. Use the analytical workflow for new questions.

~~~sh
.venv/bin/python tools/transform.py list
.venv/bin/python tools/transform.py family energy
.venv/bin/python tools/transform.py run energy.kinetic_law --operation map --inputs P070/F01 P044/F01
.venv/bin/python tools/transform.py all
.venv/bin/python experiments/B04/check.py
~~~

Each answer includes an exact expression and LaTeX, limits, units, boundary, held variables, residuals and a source fingerprint. Supply recipe keys in order. Within a batch the cited paper sets must form a connected graph in one family. This checks record linkage only. Every operation still uses its own explicit operands. A partial mapping of one formula leaves its other claims untested. The program accepts no algebra as text.

For a new mapping follow the [contract](../experiments/B04/INTERFACE.md). Review every input, shared premise and source pin. Add controls that evaluate the result independently. Review any changes to the manifest produced by calling fingerprint(catalog(), index(catalog()), read(ROOT/'docs/pins.json')) in tools/transform.py. The fingerprint covers the registry closure, metadata and recorded pins. It does not authenticate code or local upstream working trees. Preserve negative tests and rerun checks. No automatic reapproval of changed sources.

[Protocol and timings](../experiments/B04/RUN-001.md)
