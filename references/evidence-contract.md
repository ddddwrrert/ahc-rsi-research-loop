# Evidence contract (portable normalization)
Keep raw source/logs immutable. Derive machine-readable tables with source path, event IDs and hash; never fill missing values by guessing. Use arm/run_id + candidate_id as key. Record original timestamp and monotonic event sequence, version, actual allocation and commit order. No credentials or hidden reasoning.

| Group | Required observations if available |
|---|---|
| D1 candidates | allocation ID, parent, all references (exposure vs actual adoption), source/diff hashes, scores/verdicts, accepted/rejected/removed, exact source evaluated |
| D2 interaction | visible Agent/Worker instructions, tool calls/results, hypotheses and actual edits, normal completion/abort/retry, causal claim as claim not fact |
| D3 semantics | algorithm representation, constraints, objective, initialization, operations, structural and local changes; open categories; offline annotations with anchors |
| D4 evaluation | evaluator and input hashes, raw per-input score/verdict/time, solver randomness, executed vs planned input, evaluation version, failure cause |
| D5 population | parent/reference selection, candidate pool, survival, genealogy, budget/state at decision, actual randomness when observable |
| D6 meta | definition/activation/replacement/deactivation, source/version hash, actual provider invocation, expected effect if visible, before/after state and cost |
| D7 knowledge | actual carrier (file/tool/session), versions, facts vs claims, evidence references, correction, exposure vs use |
| D8 resources | allocation count, model requests/tokens/cache, API cost/estimate, CPU/wall, parallelism, failures/retries, missing measurements |

Snapshots: archive source, config, budget, population, evaluations, active provider stack and packages, visible history and known RNG at quiescent points. Remote sessions, model internals, JS closures and pending workers may be unrecoverable. Mark restore scope and test it before branching. Avoid overwriting existing archives.

Scoring: accepted and genuine algorithm failures follow official rule, including partial scores if native rule allows. For compilation failure use official overall verdict, diagnostic, source hash, planned inputs and zero executed seeds; do not manufacture 50 executions. Infrastructure failures are not valid algorithm scores. Keep old receipts and versioned corrected scores. Authoritative budget and official receipts must be independent of adaptive strategy; if only post-hoc audit, disclose. A valid score is not proof of novel code or completed worker task.

Evidence grades: A = directly verified observation; B = code/trace-supported mechanism or association; C = hypothesis; D = controlled effect within specified conditions. D does not imply generality. Record supporting and conflicting evidence, alternative explanations, cost, and falsifiable predictions. Do not force all findings into one theory.

Suggested workspace: raw/, manifests/, analysis/, snapshots/, designs/, builds/, benchmarks/, decisions/, exports/. Normalized run JSON format is in templates/run.json. Score records may be aggregate official receipts with source pointers; script cannot authenticate receipts independently. Do not mark complete without verifying actual official evidence.
