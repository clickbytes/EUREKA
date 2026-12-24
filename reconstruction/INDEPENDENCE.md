# How many of the 22 sentences are independent?

The 22 sentences are basic assumptions about motion, energy, measurement and heat. For one exact wording of them, in one small quantum system, 13 of them give all 22, and no fewer of the 22 will do. The number depends on the wording: the readings we looked at gave from 8 to 14, so it is not a number of laws of nature. A program checks the numbers 11, 12 and 13; the numbers 8, 9, 10 and 14 rest on arguments.

The class of systems is assumed and not counted: a complex vector space of finite dimension, at most two measured parts joined by a tensor product, hidden causes whose weights do not depend on what is measured, and work counted as a mean. The author wrote variant systems, and a program found which sentences fail in each. The proofs that some sentences follow from others were written by hand.

[Run record](../experiments/R282/RUN-001.md) · [exact statements](../experiments/R282/F01.md) · [variants and table](../experiments/R282/F03.md) · [proofs and bounds](../experiments/R282/F04.md) · [meaning and readings](../experiments/R282/F05.md) · [internal review](../experiments/R282/review.md) by a separate worker (not peer review) · [paper](../papers/P171/paper.pdf). The result holds only under the stated assumptions. Nothing is claimed as new.

## 1. Where the sentences come from

They are assumptions used by earlier studies in this project. An [earlier summary](SYNTHESIS-3.md) found that all 22 can hold together in one small quantum system, and argued which of them depend on others. None of them comes from the parent theory of this project. There is no space, light or gravity here.

## 2. What can be removed

NEEDED means: some variant system breaks this sentence and keeps the other 21. REDUNDANT means: proved from others.

| sentence, in short | origin | verdict |
|---|---|---|
| one reversal keeps the resting state and the chosen quantities | imported | NEEDED |
| energy is one constant times the generator of the motion | new | NEEDED |
| states have positive norm | new | NEEDED |
| a system already in the tested state gives that result surely | new | NEEDED |
| joint chance is first chance times the rule for the remaining state | new | NEEDED |
| each run has a single result | new | NEEDED; depends on a wording |
| hidden causes have nonnegative weights | imported | NEEDED; nothing observable changes |
| with hidden causes fixed, a result ignores the distant setting | imported | NEEDED; nothing observable changes |
| no cycle draws work from any number of copies | new | NEEDED |
| every reversible operation is allowed | new | NEEDED |
| states of equal energy have equal weight | imported | NEEDED; fails only if the resting state has the lowest energy |
| the number of lowest states does not change with the setting | new | NEEDED |
| the motion follows from an action | imported | REDUNDANT, or the date sentence is; one of the two must be kept |
| the motion does not depend on the date | imported | REDUNDANT, inside the action sentence |
| a map reverses the motion | imported | REDUNDANT, inside the first sentence |
| chances depend only on the state and the measurement | new | REDUNDANT, inside the wording of the joint-chance sentence |
| the motion keeps the count of states | imported | REDUNDANT, from the energy and positive-norm sentences |
| nothing done elsewhere changes a system's chances | new | REDUNDANT, from the distant-setting and single-result sentences |
| the motion is defined for negative times | new | REDUNDANT, from reversal |
| energy has a lower bound | new | REDUNDANT, from positive norm |
| the free energy is smooth | imported | REDUNDANT, from positive norm, at positive temperature |
| the norm is preserved | new | cannot fail here |

So 12 are needed, 9 follow from others and 1 cannot fail. One of the action and date sentences must be kept: 12 + 1 = 13.

Six of the 13 are independent for a cheap reason: their variant changes a part that no other sentence looks at. They are the sentences on reversal with chosen quantities, on lowest states, on allowed operations, on the two hidden causes and on positive norm. For three of these six the variant used here changes nothing that could be observed: the two on hidden causes and positive norm. If those three are taken as given, the number is 11. A norm that is positive on some states and negative on others can be observed: then energy may have no lower bound.

## 3. What the parent theory supplies

Nothing is used.

## 4. Other consistent results

- A rule of motion can be reversible and independent of the date and still not keep the count of states. The example pushes states toward one state. It is not a quantum evolution in the usual sense: it is a map that shrinks vectors and then rescales them. So reversal alone does not give the count. This corrects a remark in an [earlier note](../experiments/R272/F04.md).
- Chances given by the fourth power of the amplitude keep the joint rule and certainty, and they let one side signal the other.
- An action can use two different constants for different energy levels. So "one constant" is a separate sentence here.
- Recording every possible result keeps the other sentences, if they speak about what is recorded. If the sentence on distant settings is read as a sum over single results, this no longer works: then it is only proved that at least 12 sentences must be kept, not 13.

## 5. The separating experiment

A Bell-type run with distant settings that are chosen independently of any hidden cause, with every run counted. It asks whether one side's result frequencies depend on the other side's setting. Such a dependence would break "nothing done elsewhere changes the chances". No data are quoted here.

## Open

- Whether each exact statement is the right reading of its sentence. This is the weakest step. In the first version the code and the wording of one sentence differed, and the program did not notice.
- A machine proof of the derivations; they are hand proofs.
- Systems of infinite dimension or with three measured parts.
- Whether any such count can be made for the whole list.
