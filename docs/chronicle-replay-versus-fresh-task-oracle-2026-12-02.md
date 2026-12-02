# Chronicle: replayed regression evidence versus fresh task completion

2 December 2026, Advent Cybersecurity. Source-only review of Chawla and Koul's [ACL REALM 2026 paper](https://aclanthology.org/2026.realm-1.71.pdf). No agent, model, replay, endpoint, or malware test was run, and no raw agent traces were copied into this repository.

## What was measured

Chronicle records selected agent model, tool, and routing boundaries as input/output envelopes. In a later test, a chosen boundary can run changed code while other boundaries return recorded outputs. The paper evaluates **six small, curated three-step incidents** with deterministic simulated model boundaries; each has an unguarded tool, a corresponding guard, and a structural assertion written together. Across those fixtures, cut-point tests fail on the unguarded versions and pass on the guarded and benign-edit versions. Full replay is identical across **20 repetitions** and invokes no live model. Its separate local 4-bit Qwen3.5-4B CPU timing comparison concerns recording overhead, not the six-case correctness mechanism or a coding-agent success rate.

The mutation study generates **192** first-order guarded-tool variants. Cut-point tests distinguish **51**, while a full-stub comparator distinguishes none because it never executes changed tool code. Of the **141 survivors**, the paper says **110** do not change the recorded input's reached behavior and **31** change fields the assertion intentionally ignores. Thus 51/192 is a fixture coverage result, not a universal regression-detection percentage. The authors acknowledge that the suite was self-constructed, has no loops/retries/multi-agent routing, and does not test live-provider replay reliability.

## Drexel evidence boundary

A cut-point replay can support **pre-admission regression screening** for a later benign experiment, provided its recorded inputs and assertions are genuinely independent of the changed code. It cannot supply Drexel's post-admission observation. The replay deliberately fixes selected outputs from an earlier incident; it does not establish an accepted code artifact active in one target process, preserve a remote session, or issue a fresh independently checked task after version 1 and version 2. A per-name count guard also misses count-preserving boundary reordering, and unmarked nondeterministic calls can escape the recording. These are explicit limits in the paper, not observed Drexel failures.

The future protocol should keep replay outcomes in an **offline candidate-check column** and require separate live records for artifact identity, active invocation, process/image lineage, and a new task/result pair after each revision. Chronicle contributes a way to make a prior failure testable; it does not change the fixed 31-case ledger or the current public-evidence conclusion.
