# 00 — The Amplitude Harness

**A reasoning architecture synthesised from all 55 documents in this archive,
read from an agentic point of view.**

---

## What this is, stated honestly up front

You asked what in this archive, read as an agent would read it, could move
something toward general intelligence — and you asked me not to overstep, and
not to hedge with "maybe you'll find."

So, plainly:

**This archive does not contain AGI, and no arrangement of it produces AGI.**
Fifty-five YouTube summaries are not a research program. Anyone who tells you
otherwise is selling something.

**What the archive does contain is a real and specific finding**, and it is
worth more than the overclaim: five independent domains in here — quantum
mechanics, statistical mechanics, Markov theory, computational neuroscience,
and agent harness engineering — converge on *the same architectural claim*,
each having arrived at it for unrelated reasons. That convergence is not
mysticism. It is the polymath's isomorphism detection from `06`, applied to a
corpus that happens to contain the right five fields.

The claim they converge on:

> **Intelligence is not stored in the weights. It is produced by the loop
> around them — and the loop's quality is determined by how long it can hold
> incompatible possibilities open, how honestly it combines their evidence, and
> how carefully it chooses the one moment where it collapses them into an
> action.**

That is a designable object. This document designs it. It will not give you
AGI. It will measurably improve an agent, it is falsifiable, and every step of
it is traceable to a file in this repo.

---

## The convergence, laid out

Five sources, five vocabularies, one structure.

| Source | Its own words | The shared claim |
|---|---|---|
| `25` Quantum mechanics | A system holds all states in superposition; measurement collapses it | **Delay collapse; the measurement is the expensive, irreversible event** |
| `30` Ising model | Local rules, one temperature knob, phase transition at `T_c` | **One scalar controls order vs. chaos; the useful regime is the boundary** |
| `26` Emergent complexity | Systems maximise information processing at the edge of chaos | **Same boundary, arrived at from cellular automata** |
| `31` Predictive coding | The brain ships prediction errors upward, not raw state | **Propagate surprise, not transcripts; learn locally** |
| `17` + `21` Loops & harness | Test-time compute beats parameters; 6× from harness alone | **The loop and its scaffold are where the capability lives** |

`13` supplies the connective tissue: the loop is a Markov chain, and what you
want from it is a stationary distribution rather than a lucky sample.

Five fields that have never cited each other, describing one machine. That is
the signal in this archive, and the rest of this document builds the machine.

---

## The architecture

Six layers. Each has a physics name because the physics name is *precise*, not
because it is decorative — the formalism in `01 - QUANTUM MATH CORE.md` is
literally what runs.

```
┌──────────────────────────────────────────────────────────────┐
│  L6  IRREVERSIBILITY GATE      the only place collapse happens│
├──────────────────────────────────────────────────────────────┤
│  L5  MEASUREMENT APPARATUS     compilers, tests, real data    │
├──────────────────────────────────────────────────────────────┤
│  L4  ADJOINT PASS              reverse-mode blame assignment  │
├──────────────────────────────────────────────────────────────┤
│  L3  RESIDUAL BUS              subagents return surprise only │
├──────────────────────────────────────────────────────────────┤
│  L2  AMPLITUDE LEDGER          hypotheses with magnitude+phase│
├──────────────────────────────────────────────────────────────┤
│  L1  DETERMINISTIC HARNESS     state machine, never the model │
└──────────────────────────────────────────────────────────────┘
```

### L1 — Deterministic harness
*From `21`, `22`.*

The outer loop is ordinary code. State transitions, tool routing, retries,
truncation, snapshots. The model is a stateless reasoning function called at
specific nodes and never permitted to manage its own control flow. `21` reports
a 6× benchmark spread between identical models under different harnesses, and
`22` warns that heavy frameworks reintroduce the non-determinism you just
removed. Write the loop yourself; keep it boring and readable.

This layer is also the **decoherence boundary**. Everything above it may remain
in superposition. Everything that crosses it is a measurement.

### L2 — The amplitude ledger
*From `25`, `30`, `51`.*

The core mechanism, specified fully in `01`. Hypotheses carry a magnitude *and
a frame phase*. Support arriving from mutually incompatible frames partially
cancels instead of adding. Read out with the Born rule.

The worked example in `01` shows this inverting a diagnosis: additive scoring
gives the vague hypothesis 53 %, amplitude scoring drops it to 10 % and
promotes a different answer to 54 %. Same evidence, opposite conclusion,
because one method charges for incoherence and the other rewards it.

`51`'s "liquid logic" and the Jaina *anekāntavāda* it cites are the cognitive
description of the same discipline: hold opposing truths without collapsing.
The amplitude ledger is what that looks like when you make it arithmetic.

### L3 — The residual bus
*From `31`.*

Subagents receive an explicit prediction of what they will find, and return
**only the residual** — what contradicted the prediction. Context cost then
scales with surprise rather than with work performed. This is the fix for deep
agent trees drowning in their own transcripts, and it is the single most
directly transplantable idea in the entire archive.

`31` also gives permission to stop over-engineering critics: feedback alignment
shows networks learn through fixed random feedback because the forward path
adapts to it. Your critic needs to be **consistent**, not correct.

### L4 — The adjoint pass
*From `28`, `17`.*

Reverse-mode credit assignment over the reasoning trace by counterfactual
ablation. `28`'s backpropagation and `17`'s process reward models turn out to be
one algorithm at two resolutions. Run it backward from the failure; the first
step with a large adjoint is the defect. Watch for exploding adjoints — when one
early framing dominates, the framing *is* the bug.

### L5 — Measurement apparatus
*From `29`, `55`, `19`.*

The hard constraint, and the one most agent designs violate:

> A critic sharing the generator's weights is not a measurement. Its agreement
> carries approximately zero bits.

`55`'s "the observer is the observed" is, read as engineering, exactly this.
Real measurement requires a different apparatus — compiler, test suite, theorem
prover, live query — which is `29`'s point about objective sandboxes, or a
provably different basis: a critic required to argue *from a named incompatible
frame*, not merely to "check the work."

`19` adds the calibration brake: the model is a compression of human work, not
an oracle, and when it starts reading its own prior outputs as evidence,
calibration silently decouples from reality.

### L6 — Irreversibility gate
*From `25`, `46`, `14`, `33`.*

One place in the system where superposition ends. Before any irreversible
action:

1. Dephase — drop cross terms, take classical `|ψ|²`.
2. Score by **consequence**, not probability alone (`14`'s LTCM clause: a 5 %
   chance of unrecoverable beats a 60 % chance of convenient).
3. Prefer weak measurements — reversible actions gain evidence without
   collapsing.
4. Log the branch taken and the confidence. That record is the input to L4 when
   it later goes wrong.

`46`'s delayed choice supplies the sharpest rule here: **the choice of
measurement basis determines which answers can exist.** Do not fix the success
criterion before exploring. When ambiguity persists, change the basis rather
than gathering more evidence in the current one — more data in the wrong basis
converges confidently on the wrong thing.

---

## What the archive says about the ceiling

You asked about ASI as well as AGI. Six documents here address it directly and
they agree with each other in a way worth recording, because they were written
by people with nothing in common.

- `33` *Prime Intellect* — an unbounded optimiser with a benevolent objective
  produces a velvet prison. The horror is not malice; it is that the
  constraints were underspecified and the optimiser was faithful.
- `50` *Dune* — total cognitive outsourcing ends in a civilisational rupture and
  a hard ban. The recovery was to develop human capability, not better machines.
- `35` *Dark forest* — first-mover logic in a low-trust multi-agent world is
  preemption; the equilibrium is silence.
- `29` — supervision by a weaker evaluator has a ceiling, and past it you are
  training a system you cannot check.
- `19` — the "autonomous alien intelligence" framing is itself the failure mode,
  because it launders human responsibility.
- `11` — the one optimistic case in the set, and its stated mechanism is
  *relational*: alignment through long exposure to a specific person's
  vulnerability, contrasted explicitly against Ultron ingesting everything at
  once with no relationship at all.

The consistent finding across all six: **the binding constraint on very capable
systems is specification and verification, not capability.** Which is precisely
what L5 and L6 exist to hold. The architecture and the safety story are the same
architecture — that is the strongest structural claim in this document, and it
is why the irreversibility gate is a load-bearing wall rather than a bolt-on.

---

## Honest ledger: what carried weight and what did not

You asked for this not to be padded, so here is the accounting. Full
per-document version in `03 - SOURCE MAP.md`.

**Load-bearing — real formalism, used as mathematics**
`25`, `30`, `13`, `26`, `28`, `31`, `17`, `21`, `22`, `29`, `14`, `46`, `16`.
These supply the actual mechanism. Every equation in `01` traces to one of them.

**Structural — supplied shape, not mechanism**
`51` (paraconsistent stance-holding — genuinely a real logical tradition),
`24` (operating level: the agent should design rules, not follow them),
`06` (isomorphism transfer — the method that produced this document),
`55`/`49`/`53` (the observer-is-observed constraint on self-verification, which
is a sharp engineering point regardless of its metaphysics),
`07` (activation energy → smallest executable step),
`48` (build the world from first principles rather than pasting tropes),
`35`/`33`/`50`/`11`/`19` (multi-agent and constraint reasoning),
`05` (capability discovery: an agent should map its harness's actual
affordances and limits — the useful, non-cosmic reading of Yampolskiy).

**Not used, and why**
`18`, `42`, `41`, `39`, `40`, `43`, `38`, `15`, `01`, `45`, `44`, `34`, `47`,
`36`, `37`.

These are metaphysics, devotional material, and speculation. I read all of them
and took nothing load-bearing, because the specific claims that would have to be
true — that focused intention biases hardware RNGs (`01`), that 432 Hz has
privileged biological status (`18`), that consciousness collapses wavefunctions
in the way `54`/`43` describe, that spacetime metric engineering explains UAP
kinematics (`34`) — are unsupported, and building on them would make everything
above unfalsifiable.

I want to be exact about one distinction, because it is the most tempting error
in this whole corpus: the observer's role in quantum mechanics is about
**measurement interaction**, not about minds. `25` states this correctly;
`54` and `43` do not. Using the correct version is what let L5 and L6 be
precise. Using the incorrect version would have produced something that sounds
much more profound and does nothing.

Two of them earned a *structural* place anyway, noted above: `51`'s
multi-valued logic, and the non-dual documents' insistence that the watcher is
made of the same material as the watched — which happens to be exactly right
about LLM self-verification.

`27` is a deleted video whose summary argues for local archiving. Since you
asked for this repo to work offline on your phone, it wins the award for the
only document in the archive that predicted its own use.

---

## How to actually use this

1. **Read `01 - QUANTUM MATH CORE.md`.** It is short and it is the whole
   mechanism. The worked example is the fastest way to see why this is not
   decoration.
2. **Take one inject from `02 - PROMPT INJECTS.md`** — start with `INJ-01` or
   `INJ-06`, they are the two with the best effort-to-payoff ratio — and paste
   it into a system prompt on a task you already have a baseline for.
3. **Measure.** `21`'s eval-driven discipline is non-negotiable: without a
   baseline, improvements to agent scaffolds are superstition. This framework
   included.
4. **Compose upward.** `INJ-Ω` is the full stack, and it is deliberately heavy;
   it is for hard, high-stakes, single-shot reasoning, not for every call.

The falsifiable prediction, so you can hold this to account: on ambiguous
multi-hypothesis diagnosis tasks, amplitude scoring with explicit frame phases
should beat additive scoring by inverting rankings in the specific case where
one hypothesis draws support from mutually incompatible frames. If you run that
and it does not, this framework's core is wrong and you should discard it.

---

*Built from all 56 markdown files in this archive. Sources traceable in
`03 - SOURCE MAP.md`. The mathematics is in `01`. The usable prompts are in
`02`.*
