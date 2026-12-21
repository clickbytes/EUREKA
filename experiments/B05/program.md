# B05 analytical program package

- Frozen plan: `18ff9c61a915606234d8bc4635c5937a2c7a676f`.
- Plan SHA-256: `8cd08af594e12a708353ea976ed850753071c146d99f4109a78d25ae3d04601b`.
- Date: 2026-12-21. Final check completed 14:04:37 UTC.
- Files in this scope: `docs/ANALYTICAL-PROGRAM.md`, `integrations/campaigns.json`, this independent check and this run note.

## Result

The campaign catalog follows the requested A01–A12 scope and order, with every campaign proposed. It uses exact lab keys from `docs/pins.json`; `objectivity` and `SPECIAL-THEORY-OF-OBJECTIVITY` remain distinct. The OP01–OP16 taxonomy, L0–L10 scale and eleven role mappings are catalog entries, not claims that an engine implements them. The program explains the first five formula targets, gives their Mermaid sequence and human-readable questions, and records why the five appearances of $c^2$ are not independent determinations.

Two known examples are checked independently: P018/F03's fixed-momentum receiver increment is rationalized exactly with SI dimensions, and P022/F03's zero-share branch recovers the P001/D01 root with the b→1 limiting branch distinguished from the excluded b=1 input.

## Commands

```sh
.venv/bin/python experiments/B05/program_check.py
python -m json.tool integrations/campaigns.json >/dev/null
sha256sum experiments/B05/PLAN.md docs/ANALYTICAL-PROGRAM.md integrations/campaigns.json experiments/B05/program_check.py
```

Full check output:

```text
PASS A01-A12 queue order, proposed statuses, exact pinned labs and separate lab identities
PASS OP01-OP16, L0-L10 and eleven role mappings
PASS independent P018 receiver identity, SI dimensions, P022 zero-share root and limit/invalid branch
```

JSON parsing also exited 0 with no output. Recorded SHA-256 values:

- `experiments/B05/PLAN.md`: `8cd08af594e12a708353ea976ed850753071c146d99f4109a78d25ae3d04601b`
- `docs/ANALYTICAL-PROGRAM.md`: `16932f37a4d9fba8d75379ab66279d73f20c5f5aaa6b93c5536250c8d39427c5`
- `integrations/campaigns.json`: `3a3fd286e51e97b5843cf072ce29302889276704b9c552aefc52c5dcdd222218`
- `experiments/B05/program_check.py`: `58081c9f55bece8c0aeb0928a2f646d45a322c3a8ab59f6c31d16579a73a8308`

## Corrections and gaps

An initial draft inferred a different campaign list, operation vocabulary and level scale from the B05 plan. The coordinator supplied the required A01–A12 scope, OP01–OP16 order, L0–L10 names and role list; the draft was replaced before running the final checks. No failed test run remains unreported.

No simulations or external-lab programs were run. The two exact checks verify stated algebra and dimensions only. Every A01–A12 campaign remains proposed, no cross-lab review is claimed, and a time-reconstruction study still requires a separate protocol.
