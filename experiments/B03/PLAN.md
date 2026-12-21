# B03 · Where does transformation throughput go?

Engineering audit, 2026-12-21. Coordinator, source 1f878a0. Existing B01, B02 and R111–121 controls only. No scientific evidence or paper IDs. Use pinned inputs in docs/pins.json read-only. Workload and previous results known before testing.

~~~mermaid
flowchart LR
 A[1 Count executable formulas] --> B[2 Time five symbolic controls]
 B --> C[3 Attribute integrated check time]
 C --> D[4 Compare focused checks and packaging cost]
 D --> E[5 Budget a reviewed formula sprint]
~~~

Measure one configured baseline with --pins, timestamp line arrivals with a monotonic clock and preserve full output. Identify expensive intervals, including process startup and stdout latency. Run the same 11 recent check scripts sequentially and with up to three workers, three paired trials alternating order, compare full outputs and require zero exits. Time five B01 controls in separate interpreters versus one fresh shared interpreter, three paired trials with identical JSON, no persisted result cache. Compare six pairwise B02 calls with one scan if semantics agree. Count atlas, dependency, board and translation coverage. Inspect prior commit chronology and generated-file mix without inferring labor time from Git. Report seconds, counts and ratios, exact answer matching and observed spread. Include an independent review of bottlenecks and five linked proposed next operations. Do not equate repeated computations, rows, or cache hits with discoveries. Stop when controls match or failure is documented, within ten minutes. Commands from root use .venv/bin/python experiments/B03/benchmark.py and .venv/bin/python -u tools/check.py --pins. Separate operational recommendations from measurements. No changes to scientific protocols or code dispatch.
