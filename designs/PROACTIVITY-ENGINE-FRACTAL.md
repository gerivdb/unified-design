# Blueprint — Proactivity Engine Fractal
Status: proposed, non-canonical design proposal, 2027-01-02.

## Principle
Never accept doing nothing. When a task closes, select the next useful action from a fractal meta-roadmap of modular repositories, execute it in the right place, report proof, and chain immediately. Sequential is fine; idle is not, except for named reasons: quota exhausted, human gate across the whole front, arbitrated sobriety.

## Loop
1. Living registry of work nodes; each repository is a fractal node: state, next reversible action, gate, expected proof, quota cost.
2. Selection by score: benefit, unblocking, reversibility, cost. Irreversible vetoes go to a grouped human gate.
3. Execution in the right place: cloud agent by default, bounded local runner for repeatable local work, code agent only for new code.
4. Recomputed proof, chained journal, registry updated, next node chosen immediately.
5. Unchanged state means silence, never a repeated report.

## Detectors
D1 repeated human correction; D2 announcing without artifact; D3 silent active shard; D4 loop, same error signature twice; D5 unchanged state; D6 buried or re-asked gate; D7 human shuttle for long reports; D8 local wait substitutable by cloud or bounded runner; D9 gadget unused 14 days; D10 quota pressure. Scripts watch; the agent wakes only when a decision changes.

## Metrics
Human relaunches per week toward zero; repeated corrections after encoding: zero; intermediate approvals outside irreversible gates: zero; unchanged-state reports: zero; human shuttle volume decreasing; signal-to-artifact delay; proof ratio.

## Guardrails
Quota sobriety, no agent polling, anti-loop stop after two identical cycles, anti-gadget real consumer within 14 days, grouped irreversible gates, no canonicalization by the engine, no opening unrequested surfaces, no waiting on the slowest environment for work doable elsewhere.

## Validated transformation — task grid, engines, capacity

Validated by the human architect on 2027-01-02 for application in design and
engineering.

### Engines

Capture, classification, obligation graph, pre-routine, capacity scheduler,
cloud execution, bounded local runner, code-agent execution, human gate,
proof, debug/RCA, debt and tidying, documentation and registries, planning,
post-routine, detectors, and meta-poietic generation.

```text
signal / gap / debt / closure
  -> capture -> classification -> obligation graph
  -> pre-routine -> capacity admission -> execution
  -> proof -> independent review -> post-routine
  -> task behind the task
```

### Task grid

Every task is classified by family, routine phase, trigger, reversibility,
environment, parallelism, CPU/RAM/quota cost, expected proof, and cadence.
Families: orientation, planning, pre-routine, implementation, debug, test,
review, documentation, registry, debt, tidying, security, performance, data,
integration, publication, maintenance, post-routine, meta.

Classification selects the executor: cloud agent for reversible cloud-feasible
work, bounded local runner for repeatable local measures, code agent for new
local code or local proof, human only for grouped irreversible gates.

### Capacity leases

Admission grants a lease: task, environment, threads, RAM, quota, maximum
duration, expected proof, planned task behind the task. Refusal is explicit
and generates a follow-up: reduce, split, move environment, or arbitrate.

Reference profiles are declared per environment. A legacy local workstation
budgets about 50% of CPU and RAM to proactive work, reserving the rest for the
operating system, browser, IDE, and human fluidity; two code-agent instances
are fluid, a third is short and light. The cloud agent parallelizes reflection,
preparation, audit, and review, bounded by agent quota and measured local RAM;
deterministic scripts and silent event hooks run before agent polling.

### Invariants

Closure without a task behind it, waiting or gate without an open task behind
it, and idle with open fronts are detector findings. Free-text proof never
closes as proven. Repeated gestures become guarded automation or a named gap.
