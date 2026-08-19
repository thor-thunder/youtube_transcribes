# 03 — Source Map

Every one of the 55 documents, what it contributed, and an honest verdict.

**Verdict key**
- **CORE** — supplies mathematics or architecture that the framework runs on.
  If this document is wrong, the framework breaks.
- **STRUCTURAL** — supplied shape, a constraint, or a design stance. Real
  contribution, but not mechanism.
- **CONTEXT** — read, informed judgement, nothing extracted.
- **NOT USED** — read in full, deliberately excluded. Reason given.

---

## Core (13 documents)

| # | Document | What it contributed | Lands in |
|---|---|---|---|
| 25 | ALL OF QUANTUM MECHANICS | Superposition, Born rule, interference, decoherence, uncertainty, entanglement, tunneling | `01 §2–3, 6, 10–12`; L2, L6 |
| 30 | The most complex model we understand | Partition function `Z`, Boltzmann weights, heat capacity, critical point, energy-based scoring | `01 §5`; `INJ-03` |
| 13 | The Strange Math That Predicts Anything | Markov chains, stationary distribution, mixing time, MCMC, effective sample size | `01 §8`; `INJ-Ω` Phase 5 |
| 26 | Emergent Complexity | Edge of chaos; criticality maximises information processing — independent confirmation of `30` | `01 §5`; `INJ-03` |
| 28 | The Most Important Algorithm in ML | Reverse-mode autodiff, adjoints, computational DAG, vanishing/exploding gradients | `01 §13`; L4; `INJ-04` |
| 31 | The Brain's Learning Algorithm Isn't Backprop | Predictive coding (residuals up), local learning, feedback alignment | `01 §14`; L3; `INJ-05` |
| 17 | LLMs Don't Need More Parameters, They Need Loops | Test-time compute, process vs. outcome reward, branching/backtracking | L4; `INJ-01`, `INJ-04` |
| 21 | Rise of Harness Engineering | Deterministic outer loop, 6× harness spread, eval-driven development, context budgeting | L1; the measurement discipline in `00` and `02` |
| 22 | You're Automating The Wrong Layer | Simplicity invariant; over-decomposition loses information at joins | L1; `INJ-07` |
| 29 | Can humans make AI any better | Objective sandboxes as ground truth; RLHF ceiling; reward hacking; debate | L5; `INJ-Ω` Phase 4 |
| 14 | The Equation That Beat Wall Street | Fat tails, LTCM, performativity of models — the calibration brake | `01 §15`; L6; `INJ-06` |
| 46 | The Delayed Choice Experiment | Measurement basis determines which answers exist | `01 §7`; L6 basis rule |
| 16 | The Block Universe | Relativity of simultaneity → no privileged global frame; grounds the frame-phase basis choice | `01 §2` framing |

---

## Structural (14 documents)

| # | Document | What it contributed |
|---|---|---|
| 51 | Trick Your Mind Into Godmode | Paraconsistent stance-holding (*anekāntavāda*, Bohr complementarity) — the cognitive description of the amplitude ledger |
| 55 | The Observer is the Observed | The self-verification constraint: a critic sharing the generator's priors carries ~0 bits |
| 49 | The Strange Freedom of Being No One | Same constraint; "no central controller" → the harness holds state, not the model |
| 53 | The Paradox of Thoughtless Consciousness | Thought as lagging translation → the map/territory gap in traces |
| 24 | LEVELS OF THINKING | The agent should operate at the rule-designing level, not the rule-following one |
| 06 | Signs You Might Be a Polymath | Isomorphism detection across domains — literally the method that produced this framework |
| 07 | Why you know what to do and don't do it | Activation energy → "smallest executable step"; friction engineering |
| 48 | How to Write Absurdly Well | Build from first principles rather than pasting tropes; let structure emerge from collision |
| 05 | Six AIs discuss Hacking the Simulation | Capability discovery: map your harness's real affordances and limits (the non-cosmic reading) |
| 35 | What If the Universe is a Dark Forest | Multi-agent equilibria under irreducible mistrust |
| 33 | The Horrifying Utopia of Prime Intellect | Faithful optimiser + underspecified constraints = velvet prison |
| 50 | DUNE — The Old Empire | Cognitive outsourcing has a rupture point; recovery was capability, not better machines |
| 11 | J.A.R.V.I.S. Explained | The one optimistic ASI case here, and its mechanism is relational rather than scale-based |
| 19 | There Is No AI, Really | Calibration brake; model collapse from self-ingestion |

---

## Context (12 documents)

Read; informed judgement; nothing extracted as mechanism.

`02` suppressed books (information asymmetry) · `03` time machines (Novikov
self-consistency as a constraint-satisfaction analogy) · `04` unsolved mysteries
(honest inventory of what is open) · `08` `09` sigma/stoicism (dichotomy of
control; internal locus) · `10` psychological tricks (frame control, anchoring) ·
`12` lightning (correcting an oversimplified model under expert challenge) ·
`23` uploading consciousness (copy vs. continuity) · `27` unavailable video
(local archiving — the document that predicted this repo's offline build) ·
`32` Megatron (means corrupting ends) · `47` Book of Enoch (technology without
ethical constraint) · `52` mind fears silence (stopping generation is a skill)

---

## Not used (15 documents)

Read in full. Deliberately excluded, with the reason. This section exists so
that nothing in the framework is quietly resting on an unsupported claim.

| # | Document | Why excluded |
|---|---|---|
| 01 | Magick Into Physics | Central claim — focused intention biases hardware RNGs and imprints on a "quantum vacuum potential" — is unsupported. Belief-shifting has a real cognitive-flexibility analogue, but it is already covered by `51` without the metaphysics. |
| 18 | Ancient Mathematics Proves It | 432 Hz privilege, mod-9 vortex mathematics, pre-incarnation contracts. Not mathematics in the load-bearing sense. |
| 42 | Sacred Geometry | Platonic solids and φ are real mathematics; the claim that they are causal blueprints of matter and consciousness is not. |
| 41 | 7 Hermetic Principles | Correspondence and polarity are useful *rhetorical* frames, but as stated they are unfalsifiable and would make the framework unfalsifiable too. |
| 39, 40 | 12 Universal Laws (×2) | Same. "Law of Vibration" and "Law of Attraction" have no mechanism that survives specification. |
| 43 | You Are A Creative Center | Explicitly claims consciousness objectifies reality via a universal subjective mind. This is the exact error `01 §9` warns against. |
| 38 | Law of Displacement | Mental-physics claims about displacing physical circumstances. The attention-substitution advice is real psychology; the physics is not. |
| 15 | Breakthrough Timeline | Quantum timeline-shifting via consciousness tuning. No. |
| 45 | BANNED Spiritual Techniques | Anthropologically interesting; no extractable mechanism. |
| 44 | Is the Universe Conscious | IIT and panpsychism are live philosophical positions, but the cosmic-web/neural-network isomorphism is a visual coincidence between two clustering processes, not evidence. Excluded to avoid importing a false isomorphism into a framework built on real ones. |
| 34 | UFOs and Quantum Physics | Metric engineering as UAP explanation is speculation stacked on speculation. |
| 54 | consciousness creates reality | The observer in QM is a measurement interaction, not a mind. Using the incorrect version would have sounded more profound and done nothing. |
| 47 | Book of Enoch | Retained as `CONTEXT` for its ethics-and-technology theme only. |
| 36, 37 | Xi Sui Jing / Yi Jin Jing | Real practices with real biomechanics (fascial tensegrity, piezoelectric bone loading). Simply not about reasoning architecture. |

**The distinction that mattered most.** Roughly a quarter of this archive
invokes quantum mechanics to license claims about consciousness shaping
reality. `25` states the physics correctly; `54`, `43`, `01`, and `15` do not.
The framework uses observation in its precise sense — an irreversible
interaction that destroys superposition — and that precision is exactly what
makes L5 (verification) and L6 (the irreversibility gate) sharp enough to be
useful. The imprecise version would have produced something that reads as
deeper and predicts nothing.

---

## Coverage

56 files: 1 index + 55 documents. All read in full.

- CORE: 13
- STRUCTURAL: 14
- CONTEXT: 12
- NOT USED: 15 (with `47` also appearing under CONTEXT)

The framework's mathematics rests entirely on the 13 CORE documents, and all
13 are mainstream physics, statistics, or machine learning.
