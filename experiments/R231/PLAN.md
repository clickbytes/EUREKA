# R231 · How many premises do the eleven cases need together?

2026-12-24. Status: protocol, frozen before execution. FR01–FR05 and FR07 are reviewed. FR06, FR08, FR09, FR10 and FR11 are not finished, and their final verdicts are not known when this is written.

## Question

What is the smallest number of independent premises from which the eleven results follow, and in what sense is that number well defined?

## Inputs

The reviewed case pages in `reconstruction/`, their runs R220–R230 and `reconstruction/premises.json`. A premise counts as used if its verdict is NEEDED or UNRESOLVED. No new physical law may be added to shorten the list.

## Targets

**F01 · Substitution.** Replace every premise that another case derives. Then test candidate derivations between premises of different cases:
(a) an action with translation symmetry gives conservation of energy and momentum;
(b) one metric for all matter gives one boost constant for all local processes;
(c) a metric with Lorentz signature gives a finite invariant speed;
(d) equal fall for every pair with conservation gives the active mass law;
(e) universal steps of action follow from steps, conservation and enough events.
Each is proved with its exact premises or refuted by a model.

**F02 · Independence.** For every remaining premise, give a model that breaks it and keeps all the others. A single-case countermodel does not suffice if it breaks a premise of another case. Mark the rest UNRESOLVED.

**F03 · Meaning of the count.** Decide whether "the smallest number of laws" is well defined. Test the trivial collapse: a finite list of premises is equivalent to one conjunction. State which quantity survives rewording, for example independence within a fixed list, the number of free constants, or the set of excluded models.

**F04 · Free constants.** List the constants that enter the remaining premises. Separate unit conventions, dimensional constants and dimensionless numbers. State which the cases fix.

**F05 · Distance to known physics.** List the established results that do not follow from the remaining premises, such as the outcome rule of quantum theory, spin and statistics, the gauge group and matter content, and the initial state of the universe. For each premise, name one experiment that could refute it.

## Tests

- Mechanical check of the ledger: evidence paths, no circular derivation, one verdict per case and premise.
- Exact algebra for each model used in F01 and F02.
- Negative control: a premise removed by mistake must be caught by at least one model.

## Rules

Report a count only with its premise list and language. Do not call it the smallest number for physics. A premise that is only reworded has not been removed. The analysis is analytical, with no simulation. A second worker derives F01 to F03 before reading the result.

## Stop

Stop when each remaining premise is marked independent or UNRESOLVED, and the count is stated with both numbers.

Reserved: paper P120, evidence E-186.
