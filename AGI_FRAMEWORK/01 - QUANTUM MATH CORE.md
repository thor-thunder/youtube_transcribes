# 01 — Quantum Math Core

**The load-bearing mathematics of the Amplitude Harness.**

This file contains the actual formalism. Everything here is computable on a
napkin or in ten lines of Python. Nothing here requires a quantum computer,
quantum consciousness, or any claim that the brain is quantum. The claim is
narrower and stronger:

> The mathematics quantum mechanics uses to combine *uncertain, frame-dependent
> evidence* is strictly more expressive than the additive scoring that LLM
> agents actually use — and the extra expressiveness fixes a specific,
> reproducible failure mode.

Source anchors: `25` (QM), `30` (Ising / partition function), `13` (Markov /
MCMC), `26` (criticality), `28` (backprop / adjoints), `31` (predictive
coding), `17` (test-time compute), `46` (delayed choice / measurement).

---

## 1. The failure mode this fixes

Give an agent three pieces of evidence and four candidate hypotheses and it
does, in effect, additive scoring: each piece of evidence bumps a hypothesis'
score, scores are compared, highest wins. Chain-of-thought, self-consistency
voting, and "rate each hypothesis 1–10" all reduce to this.

Additive scoring has a structural bug. It cannot represent:

> *These two arguments both support conclusion X, but they cannot both be true.*

Under addition, mutually incompatible support **adds**. So the hypothesis that
collects a little support from every direction — the vague one, the one that
"could explain anything" — systematically wins. This is the formal shape of the
"theory that explains everything explains nothing" problem, and it is why
agents converge on mushy middle answers.

Amplitudes fix it, because amplitudes can cancel.

---

## 2. The state vector

Enumerate hypotheses `h₁ … h_n` spanning the answer space, plus an explicit
null `h₀ = "none of these / the frame is wrong"`. Omitting `h₀` is the single
most common modelling error; without it the distribution is forced to
normalise over a set that may not contain the truth.

Each hypothesis carries a **complex amplitude**:

```
ψ_k = r_k · e^{i θ_k}          r_k ≥ 0,   θ_k ∈ (−π, π]
```

- `r_k` — **evidential magnitude**. How much weight this line of support carries.
- `θ_k` — **stance phase**. *Which frame the support comes from.*

The phase is the whole trick. Two pieces of evidence reasoned from the same
frame have the same θ and reinforce. Two pieces reasoned from incompatible
frames have θ separated toward π and partially annihilate.

**Assigning phases.** Pick a small basis of mutually exclusive explanatory
frames for the domain and space them evenly on the circle. Three frames →
`0, +2π/3, −2π/3`. Four → `0, π/2, π, −π/2`. Frames must be chosen so that two
of them being *simultaneously* the right lens is incoherent. Examples for
software defects:

| Frame | θ | Reads the world as |
|---|---|---|
| A — timing / concurrency | `0` | ordering and interleaving |
| B — state / lifecycle | `+2π/3` | stale, cached, uninitialised data |
| C — change / deployment | `−2π/3` | something was different before |

---

## 3. The Born rule and the interference term

Readout is the Born rule:

```
P(h_k) = |ψ_k|² / Σ_j |ψ_j|²
```

Because `ψ_k` is a **sum** of contributions `ψ_k = Σ_m a_m e^{i φ_m}`, the
square expands to:

```
|ψ_a + ψ_b|² = |ψ_a|² + |ψ_b|² + 2|ψ_a||ψ_b| cos(θ_a − θ_b)
                └──── classical ────┘   └──── interference ────┘
```

The cross term is the part additive scoring throws away.

- `Δθ = 0` → `cos = +1` → **constructive**: aligned evidence is worth *more*
  than the sum of its parts.
- `Δθ = ±π/2` → `cos = 0` → **independent**: recovers classical addition.
- `Δθ = ±2π/3` → `cos = −0.5` → **partial cancellation**.
- `Δθ = π` → `cos = −1` → **destructive**: contradictory support annihilates.

That single term is the entire difference between "counting votes" and
"weighing an argument."

---

## 4. Worked example — and it changes the answer

A service is failing. Three observations, four hypotheses.

**Evidence**
- `E1` — fails on roughly 1 run in 20, non-deterministically. *(frame A)*
- `E2` — began at 14:02 UTC, the same minute as a deploy. *(frame C)*
- `E3` — restarting the service fixes it for about an hour. *(frame B)*

**Amplitudes**

```
ψ₁ (race condition)  = 0.80·e^{i0}      + 0.20·e^{i2π/3}
ψ₂ (stale cache)     = 0.70·e^{i2π/3}   + 0.50·e^{−i2π/3}  + 0.25·e^{i0}
ψ₃ (bad deploy)      = 0.90·e^{−i2π/3}
ψ₀ (none of these)   = 0.15·e^{i0}
```

Note `h₂` is the popular one: **all three** observations say something nice
about a stale cache. It has the most total support, 1.45 against 0.90 for the
deploy hypothesis.

**Additive scoring** (phases discarded, `r = Σ a_m`):

| Hypothesis | Σa | Σa² | P |
|---|---|---|---|
| h₂ stale cache | 1.45 | 2.1025 | **53.4 %** |
| h₁ race | 1.00 | 1.0000 | 25.4 % |
| h₃ bad deploy | 0.90 | 0.8100 | 20.6 % |
| h₀ none | 0.15 | 0.0225 | 0.6 % |

Additive scoring says: **stale cache, 53 %.**

**Amplitude scoring.** Evaluate in the complex plane, with
`e^{±i2π/3} = (−0.5, ±0.8660)`:

```
ψ₁ = (0.700, +0.1732)   →  |ψ₁|² = 0.5200
ψ₂ = (−0.350, +0.1732)  →  |ψ₂|² = 0.1525
ψ₃ = (−0.450, −0.7794)  →  |ψ₃|² = 0.8100
ψ₀ = (0.150,  0.0000)   →  |ψ₀|² = 0.0225
                            Σ     = 1.5050
```

| Hypothesis | \|ψ\|² | P |
|---|---|---|
| h₃ bad deploy | 0.8100 | **53.8 %** |
| h₁ race | 0.5200 | 34.6 % |
| h₂ stale cache | 0.1525 | 10.1 % |
| h₀ none | 0.0225 | 1.5 % |

**The ranking inverts.** `h₂` falls from 53 % to 10 %; `h₃` rises from 21 % to
54 %. Nothing was added or removed — only the *frames* of the supporting
arguments were tracked.

Why this is correct and not a trick: the stale-cache story was being propped up
by three arguments that cannot all be the mechanism. If it is a cache-staleness
bug, "it started exactly at deploy time" and "it's non-deterministic 1-in-20"
are pulling in directions that a single cache defect does not reconcile. The
interference term charges you for that incoherence. Additive scoring rewards
you for it.

**The operational law:**

> A hypothesis that is everyone's second choice, supported from mutually
> inconsistent directions, is usually wrong. Rank by coherence, not by count.

---

## 5. Energy form: the Boltzmann bridge

Amplitudes are easier to elicit as *costs*. Set

```
r_k = e^{−β E_k / 2}      ⟹      P(h_k) = e^{−β E_k} / Z ,   Z = Σ_j e^{−β E_j}
```

`E_k` is an **energy**: the total cost of believing `h_k` — unexplained
observations, required coincidences, violated invariants. Low energy = cheap
explanation. This is exactly the Ising / statistical-mechanics machinery from
`30`, and `Z` is the partition function.

`β` (inverse temperature) is the agent's decisiveness knob:

- `β → ∞` — greedy. Collapses to the single lowest-energy hypothesis. Fast,
  brittle, blind to the tail.
- `β → 0` — uniform. Everything equally plausible. Never commits.
- Somewhere between sits the useful regime.

### Tuning β to criticality

`26` and `30` independently say the same thing: information processing is
maximised at the phase boundary between order and chaos. Here that is not a
metaphor, it is a computation. The heat capacity

```
C(β) = β² · Var_β(E) = β² ( ⟨E²⟩_β − ⟨E⟩_β² )
```

peaks at the critical point. That peak is the value of `β` at which the
posterior is **maximally sensitive to one more piece of evidence** — the
setting where the next observation moves the distribution the most, without the
distribution thrashing on noise.

Practical recipe: sweep `β` over `[0.25, 4]`, compute `C(β)` from your energy
list, and operate at `argmax C`. For most 4–8 hypothesis problems with energies
spread over ~3 units this lands near `β ≈ 1`, which is why `softmax` with
temperature 1 is a decent default — but the sweep tells you when it is not.

---

## 6. Decoherence: where the superposition is allowed to end

Coherence is for deliberation. Decoherence is for action.

An agent's actions are its **measurements**. Writing a file, sending a request,
posting a comment — each irreversibly couples the reasoning to the environment
and destroys the superposition. So:

**Rule.** Hold every hypothesis in superposition until — and only until — an
irreversible action is required. Then dephase (drop the cross terms, take the
classical `|ψ_k|²`), commit to one branch, and record which branch you took and
at what confidence.

This is `21`'s harness principle stated in physics: the **deterministic outer
loop is the measurement apparatus**, the probabilistic model is the system, and
the boundary between them is where collapse happens. Put the boundary anywhere
else and you get either paralysis (never collapsing) or the standard agent
failure of collapsing on step one and rationalising for twenty more.

**Irreversibility budget.** Score each available action by how much of the
state space it destroys. Prefer actions that are cheap to undo — they are weak
measurements, and they let you gain evidence without collapsing. Reading a log
is a weak measurement. `git push --force` is a strong one.

---

## 7. Delayed choice: the question determines the answer

`46`'s real content, stripped of retrocausality: **the measurement basis is a
free choice, and it determines what can be found.** An agent that fixes its
evaluation criterion before exploring has already constrained which answers are
representable.

Operationally:

1. Explore *before* fixing the success criterion, where the criterion is not
   externally given.
2. When you do fix it, log it as an event — that is the collapse, and it is the
   step most likely to be wrong.
3. If results are ambiguous, the correct move is often to change the basis
   (re-frame the question), not to gather more evidence in the current basis.
   More data in the wrong basis converges confidently on the wrong thing.

---

## 8. Markov structure: how many self-critiques actually count

`13` gives the agent loop its real name: an iterative reason-critique-revise
cycle is a **Markov chain on hypothesis space**, and the thing you want is its
**stationary distribution**, not any single sample.

Two consequences:

**Mixing time.** Successive iterations are correlated. Diaconis' seven-shuffle
result is the useful intuition: a chain needs a characteristic number of
*genuinely decorrelating* steps before samples are independent. A self-critique
that does not change the frame is a shuffle that does not shuffle.

**Effective sample size.** If you draw `N` samples with lag-`t` autocorrelation
`ρ_t`:

```
N_eff = N / (1 + 2 Σ_{t≥1} ρ_t)
```

Self-consistency voting with `N = 20` correlated samples can carry the evidence
of `N_eff ≈ 2`. Treating them as 20 is the single largest source of
overconfidence in agent scaffolds. **Discount by measured autocorrelation, or
force decorrelation by rotating the frame between samples.**

---

## 9. The observer is the observed

`55` and `49` say it as non-duality. It is also a precise statement about
verification:

> A critic that shares the generator's weights is not an independent
> measurement. Its agreement carries approximately zero bits.

Information gain from a check is `H(prior) − H(posterior)`. If the checker
draws on the same priors, the same training data, and the same framing as the
generator, the posterior barely moves regardless of the verdict, and the
"verified" label is theatre.

Only two things constitute real measurement:

1. **A different apparatus** — a compiler, a test suite, a theorem prover, a
   real query against real data. `29`'s objective sandboxes. These are the only
   sources of hard ground truth an agent has.
2. **A provably different basis** — an adversarial reframing that demonstrably
   changes θ, e.g. requiring the critic to argue *from a named incompatible
   frame*, not merely to "check the work."

Self-consistency is a coherence test, never a correctness test. Never report
it as correctness.

---

## 10. Uncertainty: the specificity–generality tradeoff

QM's `Δx·Δp ≥ ℏ/2` has an honest analogue here, though it is a design
heuristic and not a theorem: a prompt that constrains its output distribution
tightly generalises across fewer task instances.

```
H(output | prompt)  small   ⟹   coverage of task space   small
```

You cannot maximise both. This is bias–variance wearing a different hat, and it
is why "one perfect universal prompt" is not a thing. Design the pair
deliberately: high-specificity injects for narrow repeated tasks, wide ones for
exploration, and switch between them rather than seeking a compromise that is
mediocre at both.

---

## 11. Entanglement: when your decomposition is invalid

The engineering content of Bell's theorem (`25`) is about **factorizability**,
not spookiness.

You decompose a task into subtasks `A` and `B`, solve them independently, and
aggregate. That is only valid if the joint distribution over their outcomes
factorises given the context you passed down:

```
P(a, b | x, y)  =  Σ_λ  p(λ) · P(a | x, λ) · P(b | y, λ)
```

If it does not — if there is a shared latent your aggregator never modelled —
then no independent assignment of subtask answers reproduces the correct joint,
and your aggregation is provably lossy no matter how good each subagent is.

**Diagnostic (this is an engineering test inspired by Bell, not a physical Bell
test — stated plainly so nobody oversells it):** re-frame subtask `A` alone and
re-run. If `B`'s verdict systematically flips too, `A` and `B` are entangled
through a latent you did not pass. Fix by solving them jointly or by lifting the
latent into explicit shared context. Do not fix by adding an aggregator LLM;
that just hides the loss.

This is the formal reason `22`'s warning holds: over-decomposed multi-agent
graphs lose information at every join that the joins cannot recover.

---

## 12. Tunneling: budget for the improbable path

A non-zero amplitude beyond a barrier means low-probability transitions
sometimes carry the whole solution (`25`). Concretely: reserve a fixed slice of
test-time compute — 10–15 % is a reasonable default — for the hypothesis your
scoring ranks last but has not *excluded*. Simulated annealing with an
occasional low-β excursion is the same idea. Agents that spend 100 % of budget
on the current argmax never escape a local basin, and most genuinely hard bugs
live in one.

---

## 13. The discrete adjoint: credit assignment without gradients

`28` gives reverse-mode autodiff; `17` gives process reward models. They are
the same algorithm at different resolutions, and naming that is useful.

There is no gradient through a reasoning trace, but there is an adjoint. Treat
the trace as a DAG of steps `v`. Define `v̄ = ∂L/∂v` — how much the final error
is attributable to step `v` — and estimate it by **counterfactual ablation**:
re-run the trace with `v` replaced by its most plausible alternative and measure
the change in outcome.

Run the pass in reverse from the failure, exactly as backprop does, and stop
early: adjoints decay, and the first step with a large `|v̄|` is your defect.
This is a **process** reward, not an outcome reward — it catches the trace that
reached the right answer through broken reasoning, which outcome scoring
structurally cannot.

Watch for the two pathologies backprop has, which have exact analogues:
- **Vanishing adjoint** — long traces where no single step looks responsible.
  Fix with residual structure: force each step to restate the load-bearing
  claim it inherits, so blame has a path back.
- **Exploding adjoint** — one early framing choice dominates everything. That
  is a signal the framing *is* the bug, not a step in it.

---

## 14. Predictive coding: subagents return residuals

`31`'s architecture, applied directly. The brain does not ship raw sensory data
upward; it ships **prediction error**.

Protocol:

1. Parent states its prediction `p̂` of what the child will find, explicitly,
   before dispatch.
2. Child does the work.
3. Child returns **only the residual** `ε = actual − p̂`: what surprised it,
   what contradicted the prediction, what the parent must update. Not a
   transcript.

Context cost then scales with **surprise**, not with work done. A subagent that
confirms expectations costs almost nothing to report. This is the single
highest-leverage fix for context exhaustion in deep agent trees, and it comes
straight out of `31` rather than out of any prompt-engineering folklore.

Bonus from `31`: **feedback alignment** — networks learn through fixed *random*
feedback weights because the forward path adapts to align with them. The
implication for agents is liberating: your critic does not need to be correct or
symmetric. It needs to be **consistent**. A stable, imperfect, clearly-specified
rubric outperforms a brilliant critic whose standards drift between calls.

---

## 15. Fat tails: the LTCM clause

`14` is the mandatory brake on everything above. Black-Scholes was elegant,
correct within its assumptions, and blew up a fund run by its own Nobel
laureates, because the Gaussian tail assumption was wrong and the model had
become the market.

Two disciplines follow:

1. **Never size an irreversible action by a modelled probability alone.** Weight
   by consequence. A 5 % chance of an unrecoverable outcome dominates a 60 %
   chance of a convenient one.
2. **Watch for performativity.** Once an agent's own outputs become the inputs
   it later reads — its own commits, notes, comments, prior traces — the model
   starts shaping the world it is measuring, and its calibration silently
   decouples from reality. `19`'s model-collapse warning is the same
   phenomenon. Periodically re-anchor on sources the agent did not produce.

---

## 16. Minimal implementation

```python
import cmath, math

FRAMES = {"A": 0.0, "B": 2*math.pi/3, "C": -2*math.pi/3}

def amplitude(contributions):          # [(magnitude, frame), ...]
    return sum(a * cmath.exp(1j * FRAMES[f]) for a, f in contributions)

def born(psis):                        # {name: complex}
    w = {k: abs(v)**2 for k, v in psis.items()}
    Z = sum(w.values())
    return {k: v/Z for k, v in w.items()}

def boltzmann(energies, beta):         # {name: energy}
    w = {k: math.exp(-beta*E) for k, E in energies.items()}
    Z = sum(w.values())
    return {k: v/Z for k, v in w.items()}

def heat_capacity(energies, beta):     # peak ⇒ critical β
    p = boltzmann(energies, beta)
    m1 = sum(p[k]*E for k, E in energies.items())
    m2 = sum(p[k]*E*E for k, E in energies.items())
    return beta*beta*(m2 - m1*m1)

def critical_beta(energies, lo=0.25, hi=4.0, n=200):
    betas = [lo + (hi-lo)*i/(n-1) for i in range(n)]
    return max(betas, key=lambda b: heat_capacity(energies, b))

def n_eff(N, autocorrs):               # autocorrs = [ρ₁, ρ₂, ...]
    return N / (1 + 2*sum(autocorrs))
```

That is the entire quantitative core. Everything in `02 - PROMPT INJECTS.md`
is a way of making a language model execute this without a Python interpreter.
