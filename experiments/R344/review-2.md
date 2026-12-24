# R344 review 2: outsider reading of P186 and decisions.md

Reader: a physicist from another field. Sources: `papers/P186/paper.pdf` (6 pages) and `decisions.md` only. One reading. No source was checked, and the pinned STO file was not opened.

## 1. What I understood

**What the theory says.** A statement counts as objective if it survives five kinds of redescription together (coordinates, units, reference clock, labelling of a history, renormalisation scale). From this it takes a rule: nothing fixed and non-dynamical except the light cones. So the ratios of the particle-physics mass scales to the Planck mass must be fields that could vary. Matter provides duration through the trace T. Optionally, the cosmological constant is set by an average over the whole history of the universe, which in a uniform model forces space to be closed and to recollapse.

**What is assumed.** The list of five. The selection rule. Masses of the form a Lambda_QCD + b v with alpha and Yukawas fixed. For the closure, a finite history, uniformity, and one expansion and one collapse.

**What is known.** Nearly every ingredient, each with an earlier source. A common change of both ratios is invisible to matter alone. Current data show no drift and no open space at high significance.

**What could fail.** Two detected drifts that do not follow the ratio relation, a mismatched composition-dependent force, or (global form only) open space. The size of any effect may be zero, so null results never count against it.

**Where I had to guess.**
- What STO adds beyond Damour-Donoghue plus Kaloper-Padilla. I guessed: only the packaging and the motivating principle.
- How the selection rule follows from the definition of objectivity. The text says "From it STO draws"; no step is shown. I guessed it is not a derivation.
- What the "reference clock" and "labelling of a history" changes are.
- What S2 states. I guessed it is the quotient relation in the table.
- What "the vacuum curvature is fixed by the history of matter" has to do with the word "objective". I found no link.
- What "EUREKA" is.

**One physics point a reader will stop at.** The table lists open space (Omega_K > 0) as what would contradict the global form, then prints 10^3 Omega_K = 2.3 +/- 1.1, about two standard deviations on the open side. Footnote [c] sets it aside without saying what a reader should conclude. "Beyond errors" gives no threshold. The proof also excludes flat space, and Omega_K measures the observable region, not "space as a whole".

Replacement for the table cell "space as a whole is open, Omega_K > 0 beyond errors":
> a measured Omega_K > 0 (open space) at high significance, fitted with dark energy of the kind the global form needs, and assuming the whole universe is like the observed part

Add to footnote [c]:
> Neither number decides the question today. The first leans toward open space at about two standard deviations, but assumes a dark energy that the global form does not allow.

## 2. Sentences, symbols and tone

### Sentences I could not follow

| Text | Exact replacement |
|---|---|
| "The word admissible is not defined apart from this list, so the list does the work." | "“Admissible” means only “one of these five”. The content of the definition is therefore the list." |
| "Since a single unit of mass can always be chosen away, the rule is applied to ratios" | "A single mass scale can always be taken as the unit, so only ratios of masses carry physical content. The rule is therefore applied to ratios" |
| "the program proofs/absolute.py checks the counting, not the rule" | delete from the running text; move to "Checks and limits" |
| "It fails in general relativity, if duration means ..." ("It" has two possible referents) | "The stronger claim, that there is no duration at all where T = 0, is false in general relativity if duration means ..." |
| "some empty solutions, such as a black hole, fix all ratios of their own durations" | "some solutions without matter, such as a black hole, have several characteristic times (for example orbital periods) whose ratios are fixed by the equations" |
| "Two orbiting black holes keep time, to the accuracy of an approximation." | "Two black holes orbiting each other also act as a clock, to the extent that the orbit is nearly periodic." |
| "This turns a question of words into one for measurement" | "The measurable question is therefore:" |
| "STO's own sentence on observability is worded too widely here." | Quote the sentence first: "STO writes: “[exact sentence, with line number]”. As worded it also excludes what gravity clocks could see." |
| "The bracket is then evaluated at the cuts; ... the cut term has the sign that helps the proof." | "The boundary term is then evaluated where the integral is stopped. If the retained history still begins in expansion and ends in contraction, that term is negative or zero, as the proof requires." |
| "(read in parts by an earlier worker of this project)" | "(we read only parts of that paper)" |
| "at least today's dust, ends convergent or cut on both sides of the maximum" | "at least as much pressureless matter as today; the integrals either converge at both ends or are stopped once before and once after the maximum size" |
| "The lifetime bound can fail for shallow cuts." | "If the integral is stopped at a low density, the lifetime bound need not hold." |
| "These are consequences to live with, not tests anyone can perform." | "Neither bound can be tested by observation." |
| "A drift of alpha is an escape from the test, since it breaks the premise, not the principle." | "If alpha also drifts, the relation S2 no longer applies: the model's assumption would be wrong, but not the principle." |
| "At an end of time the values in the closure depend on a cutoff; STO claims only a bound there" | "Near an initial or final singularity the averages depend on where the integral is stopped; STO claims only an inequality there" |
| "because a quark-mass part seems to have been subtracted already" | "because the published input seems to have the light-quark contribution removed already, so STO removes it twice (to be confirmed)". Check that this is what is meant; I guessed. |
| "It is the known lunar limit on a drift of G in other units." | "This is the familiar limit from lunar ranging on a change of G, rewritten with the nucleon mass as the unit." |
| "The statement that the clock picture holds for quantum fields in general states is not proved." | "It has not been shown that the statements about clocks above hold for quantum fields in general states." |

### Symbols and codes

**Clash: T means four things** (trace T, reading depth "T", notes T00-T03, "STO's own T2"). Replace the depth letters T/A/S/M by the words "passages", "abstract", "summary", "memory". Write "(a further statement of STO, its T2)" or drop the label.

**Second clash:** a_i in m_i = a_i Lambda_QCD + b_i v, and a(t) the scale factor; "A" also labels a body and a reading depth. Use m_i = p_i Lambda_QCD + q_i v.

**Undefined or defined too late.** Add to "Words used":
> G is Newton's constant and M_Pl^2 is proportional to 1/G. m_i and tau_i are the mass and proper time of particle i; hbar is Planck's constant. kappa = 8 pi G/c^4. Omega_m is the present matter fraction, H_0 the present expansion rate, a(t) the size of the universe relative to today, a_max its largest value, t_life the duration of the whole history. Phi is the gravitational potential divided by c^2. m_N is the nucleon mass. f_A is the fraction of the mass of A that changes with v.

(Check the last line against the definition f = bv/m before using it.)

**Project codes an outsider cannot use:** S2, S3, N1, N2, N5, H11, D3, T2; T00-T03; R301, R302, R316, R328, R338, R342, R343, R344; P185, P186; O5 (inside `decision-o5.md`); O3 and O6 in decisions.md; `docs/theory.md`, commit 27f8d868, `proofs/absolute.py`, `check.py`. None can be opened from the PDF, which gives no address for either repository.

Replacement for the sentence beginning "Labels such as S2 or N5":
> Codes in brackets (S2, T01, R328 and so on) are filing numbers of statements, notes and calculations; they can be ignored on reading. The files are available from [address or contact].

Then put the codes in brackets only, never as the subject of a sentence: "STO calls the second the two-origin model and notes that it is a case of [12] (N1)."

**Jargon that needs a half-sentence:** Compton phase, trace anomaly, sequestering, non-conformal coupling, Yukawa couplings, one loop, MICROSCOPE, DESI DR2.

### Salesmanship and self-deprecation

I found no salesmanship. Several places apologise or use gambling talk in place of information.

| Text | Replacement |
|---|---|
| "STO is at present a way of arranging known physics, with one optional bet: that space as a whole is closed." | "STO at present arranges known physics. It has one optional additional hypothesis, which implies that space as a whole is closed." |
| "We claim no novelty." (said again on p. 6 and as "No calculation here is new") | keep once: "Neither STO's ingredients nor the calculations here are claimed as new." |
| "a short search, mostly snippets" | "the search was limited; the last column shows how much of each source was read" |
| "These are pointers, not priority rulings." | "The table does not settle who was first." |
| "This does not show that they are new." | "The search was too limited to show that they are new." |
| "A short proof." | "Why the global form needs closed space." |
| "The local form is safe and gives up explaining Lambda." | "The local form cannot be contradicted by these data, and does not explain Lambda." |
| "named optional bet" | "separately named optional hypothesis" |

The opening also tells me what the text is not before what the theory is. Add as the first sentence of the paper:
> STO proposes that only statements unchanged under five kinds of redescription are objective, and concludes from this that the ratios of particle mass scales to the Planck mass should be able to vary.

## 3. Who wrote it, and acceptance

Non-acceptance is very clear: bold on page 1 and again on page 6. The theory's author is named. The writer is not: "the EUREKA project" is never explained, no person is responsible, there is no contact, and I cannot tell whether software or an AI produced the text ("an earlier worker of this project" makes me wonder). Add, filled in truthfully by the owner:
> EUREKA is [one sentence: what it is, who runs it, what part AI tools played]. Responsible for this text: [name, contact].

## 4. Would I answer a letter?

Probably yes, briefly, because the text does not overclaim and states its limits. I would not check the codes or repositories. My first question:

> Is there any observation that STO forbids and that the Damour-Donoghue model with a sequestered cosmological constant allows? If not, what does the principle of objectivity add beyond a motivation?

## 5. decisions.md for a reader without physics training

Item 1 can be decided after a gloss. Items 2 to 8 cannot: they use codes, undefined terms, or ask for a check the reader cannot do. Exact replacement for everything below the introduction:

> Words: STO's "closure" is its rule that the energy of empty space is set by the whole history of the universe. "Drift" means a slow change of something usually taken to be constant.
>
> **1. How should STO describe itself today?**
> Recommendation: "a new way of putting known physics together, plus one extra guess you can leave out (that the universe is closed, like the surface of a ball, not endless)".
> Price: it sounds smaller than "a theory". You should not claim new physics until there is an observation that could prove you wrong.
> If you say no: a physicist is likely to ask which new prediction justifies the word "theory".
>
> **2. Should the history rule be part of the core of STO, or an optional extra?**
> Recommendation: optional. The core keeps a weak version that predicts nothing about empty-space energy; the strong version is listed separately. Your own file `decision-o5.md` recommends the strong version as the core. That is a legitimate choice of taste and principle.
> Price: the core of STO no longer explains how strong the energy of empty space is.
> If you say no: STO explains more, but it then stands or falls with a universe that is closed and will one day collapse.
>
> **3. What can and cannot be observed?**
> Recommendation: "If we compare only clocks and objects made of matter, we can notice a change of mass scale only if different kinds of matter change differently."
> Price: your present sentence says more than is true. A clock driven by gravity (an orbiting moon) compared with an atomic clock could notice a change that atoms alone cannot.
> If you say no: the present sentence can be shown wrong by this example.
>
> **4. What result would prove the model wrong?**
> Recommendation: say that finding a drift larger than today's limits would not count against STO, because STO allows drift. It would count against STO's mass model if drifts seen with different pairs of clocks were not in the proportion STO predicts.
> Price: this needs two drifts to be detected, and none has been. The model may stay untestable for a long time.
> If you say no: you need to name another result that would prove it wrong.
>
> **5. Where does the "size" of things come from?**
> STO's wording names two origins (the Higgs field and the strong nuclear force).
> Recommendation: say instead "from the masses built into the equations, and from the way force strengths change with energy, which includes the strong nuclear force".
> Price: less neat than "two sources", but the neat version leaves cases out.
> If you say no: keep "two sources" and call it a simplification.
>
> **6. One number is kept fixed although your rule seems to forbid fixed things. Say so?**
> The number is the fine-structure constant, which sets the strength of electricity.
> Recommendation: yes. Write that you apply the rule only to ratios of masses, that this is your choice, and that it is an open point.
> Price: readers see that the rule does not settle everything.
> If you say no: a reader is likely to raise it as an inconsistency.
>
> **7. Does matter that fell into a black hole still count in the history rule?**
> Recommendation: write "not decided". If you must choose, "no" agrees best with how STO counts time along the paths of particles (this is our reading of your text).
> Price of choosing "no": the history rule then depends on what happens inside black holes, which nobody can observe.
>
> **8. Which of two limits on the drift should STO print?**
> STO prints 8.4 x 10^-17 per year. We get 1.04 x 10^-16 per year, a limit about one quarter weaker. We think one correction was applied twice, but we are not certain and you have not accepted it.
> Recommendation: print 1.04 x 10^-16, the more cautious number, with a note that the difference is unresolved, until someone who knows the source measurement has checked it.
> Price: your headline limit looks weaker, possibly without need.
> If you say no: keep 8.4 x 10^-17 and state that EUREKA disputes it.

The wording of items 5 and 8 rests on my reading of P186, not on the sources; verify before use.
