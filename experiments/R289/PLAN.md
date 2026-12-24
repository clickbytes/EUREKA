# R289 · Fourth synthesis: what the attempts to shorten the list show

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Third synthesis](../../reconstruction/SYNTHESIS-3.md). Reserved: paper P178, evidence E-244.

**Question.** After four waves aimed at shared premises, how many premises do all reviewed cases use, and why did almost every attempt to remove one add at least one other? No new physical law may be added.

**Input.** The premise list at the commit that contains FR62, the runs R268 to R286 and the third synthesis. FR63 and FR64 are left out.

1. F01 · **Count.** Repeat the count of R272 with the same rules for all reviewed cases up to FR62. Give the change from 50 cases and its cause, with the range of readings. List every verdict changed since then.
2. F02 · **Exchanges.** For each case from FR47 to FR62 list the entries aimed at, the entries that would leave, and those that would enter. Classify each exchange: the new premise repeats the result, the new premise is weaker, the claim became weaker, or the domain became smaller.
3. F03 · **Pattern.** State and test the proposition: if a law follows from a list of premises and each premise is NEEDED, no shorter list exists inside that list. Say what this does and does not explain, and which exchange could shorten the whole list in principle. Give an example in which one premise replaces two or more, if the list has one.
4. F04 · **Decisions.** Collect the choices that the owner of the project can make (wording, restating a case, merging entries) and give the count for each choice and for all together.
5. F05 · **Answer and next.** State what is known about the smallest number of independent laws, in plain words, and rank candidates for further work by field, calibre and expected gain.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

No count is called a number of laws of nature. Every number carries its reading. A script reads the premise list at a fixed commit.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker recomputes F01 and F04 from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

Replay `.venv/bin/python experiments/R289/check.py`.
