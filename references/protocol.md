# Research protocol and gates

## P0 Intake and preflight
- Identify real framework version, task IDs, baseline hashes, evaluator, input hashes, native budget semantics, provider stack, model route, permissions, OS/runtime dependencies and resources. Inventory existing records and historical champion provenance. Choose tasks before seeing new results, including different structures where available. No forced fixed set of tasks.
- Determine native solver random sources, judge verdict/aggregation semantics, parallel time-limit interference, and actual provider API quota. Fix only experiment correctness issues common to all arms; do not label them innovations. Protect external budget and official scoring boundaries while retaining allowed dynamic strategies. Use real fixtures for accepted, compilation failure (zero executed seeds), timeout, invalid output, infrastructure error, duplicate/repaired score, concurrent allocation, and dynamic override. Do not invent verdicts. If hard isolation is impossible, propose observational audit with explicitly weaker conclusions; require approval before changing estimand.
- Gate: actual runnable entrypoints and common configuration verified; approval of paid experiment envelope. Otherwise continue offline or report blocker.

## P1 Observe original (ORCD-E0 style)
Use existing valid full trajectories or run one original 100-budget search per initial diagnostic task, if authorized. Keep both evolution layers enabled. Passive capture only. Before launching, verify hooks cover dynamic provider calls and do not change prompts, resource policy or scores. Save D1–D8 per evidence contract. Capture static/quiescent snapshots at 0, 10, 20, 40, 60, 80, 100 and pre/post effective meta revision when available; do not block search just to force snapshots. Actual allocation count may differ from events. Never claim full remote-session restoration.
Gate: run status and completeness known; missing artifacts explicitly recorded. Do not automatically rerun for minor gaps.

## P2 Bounded diagnosis (ORCD-E1/E2 style)
Pass 1: independently reconstruct chronological trajectory, not just read agent conclusions. Trace performance, actual algorithm semantics, genealogy, decisions available at the time, history and meta revisions, resource use. Examine successes as well as failures. Identify anomalous and missing events with code/log evidence. 
Pass 2 (only if useful): narrow to 1–3 hypotheses with competing explanations and falsifiers, reuse archived programs and offline replay. Distinguish association, mechanism and measured performance effects. Select at most one small intervention cycle by expected discrimination/cost; skip if design can be tested in the new framework instead. No mandatory list of 21 experiments or AHC008-specific cases.
If approved, use matched local reimplementation, fixed-program ablation, prompt/feedback intervention or short matched state branches. In branch experiments ensure multiple feedback rounds when testing learning (e.g. 4+3+3), random draws bound to slots where feasible, true state commits and actual exposure. Avoid future information leakage. Use original strategy versions, report state restoration error. If test affects solver behavior, stop and disclose. Do not merge selectively retried conditions into a balanced experiment.
Gate: decision memo with evidence, alternatives, uncertainty, design implications. Hard cutoff in SKILL.md overrides desire for further diagnosis; transition to P3. No new paid diagnostics after cutoff without explicit major-change approval.

## P3 Complete method design
Select the smallest coherent set of changes expected to improve performance; no mandatory fixed novelty count. Map each change to evidence and measurable prediction. Include objective, assumptions, derivations (do not claim a general proof of improvement), algorithm, source call sites, integration, failure modes, overhead, ablation switches and test plan. If prior evidence insufficient, label prototype hypothesis. Major change approval before implementation as configured.

## P4 Build and verify
Create new standalone directory from original licensed source; preserve original hash. Build actual code and dependencies, test native and dynamic call paths and causal mechanism use (not just storage). Use test doubles only for offline tests; clearly label. Separate framework from experimental apparatus; apply common correctness infrastructure to both comparator and new version. Test from a clean directory without original/ORCD access. See engineering reference.
Gate: tests, original integrity, portability evidence and runnable commands; disclose untested live API/OS. If fail, fix within engineering cap or deliver blocker; no false acceptance.

## P5 Benchmark
Compare original and new framework under same 100 allocation budget, 50 search inputs and scoring; pre-register independent repetitions, task weights, meaningful effect thresholds, cost ceiling, and comparison scope. One pair per task is initial screening only. Use new runs when archives do not match exactly. Historical best is a separate target, not a substitute comparator. Save failures; no extra 200 seed by default. See benchmark reference.

## P6 Decide / iterate
- Success: both historical and framework targets meet preregistered criteria; if only screening evidence, say provisional, then confirm within approved repeats.
- Mixed: inspect prespecified ablations and task-level effect sizes; modify only evidenced bottlenecks. Preserve strong variants. No selective seed removal, lucky-run stopping, or retroactive threshold changes.
- Failure: identify contradicted predictions, implementation failures or overhead; choose a new revision with a testable reason, or stop. Major direction change requires user confirmation. Never automatically increase budget.
- At max iterations/cost/time or infrastructure blocker: stop, report best verified version and unmet goals. Save decision and resume state. No guarantee of surpassing historical record.

## P7 Deliver
Package standalone source, install scripts and lockfiles, test evidence, config templates without credentials, actual run guide, benchmark and limitations, manifest with SHA-256. Retain all experiment data outside the portable framework unless required. Record original hash. No publication without user authorization.
