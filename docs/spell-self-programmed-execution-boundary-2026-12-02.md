# Spell: model-written executable orchestration versus resident payload revision

2 December 2026, Advent Cybersecurity. Source-only audit of O'Connor, [*Self-Programmed Execution for Language Model Agents*, arXiv:2605.06898v3](https://arxiv.org/html/2605.06898v3) (6 November 2026), and the author's [Spell repository](https://github.com/lukejoconnor/spell), viewed as documentation rather than run. No model, malware, endpoint, or defender was tested.

## What becomes executable

Spell is a research language and evaluator for *self-programmed execution*: a language-model completion is a program evaluated by the harness, and that program can construct the source prefix and context for a later model turn. The paper's Sections 2–3 give a direct model-output-to-executable-code mechanism. Its source-as-context design permits a completion to edit and re-evaluate its own program. A trailing-expression rule prevents effects from an earlier turn from replaying merely because that program text appears in the next turn's prefix. Separate local evaluation environments prevent nested model calls from silently mutating an opaque parent environment.

The changed code in this account is the **agent's orchestration program**, including context construction and tool-call logic. The target's application code may also be edited during a coding benchmark, but that is a separate filesystem/task outcome. The paper does not report an identified remote-access process accepting two model-written payload-code versions or a persistent remote connection checked after each version.

## Evaluation unit and limits

The paper's Section 4 and Appendix C benchmark comparisons use Terminal-Bench 1.1 and SWE-bench Lite, with independent benchmark grading of final task outcomes. In the full medium-effort GPT-5.4 comparison, Spell resolves 36/80 Terminal-Bench tasks and 171/300 SWE-bench Lite tasks; the corresponding Codex CLI counts are 39/80 and 172/300. These are separate task outcomes, not serial updates to one running network service. The author explicitly notes that harness maturity, prompts, and other conditions differ, so the comparison does not isolate the causal effect of self-programmed execution.

Appendix C.8's trace feature table narrows what the models actually used. Across retained GPT-5.4 coding traces, context-management and ordinary tool-call forms are common, while direct self-call, branching, and multi-agent forms are rare or absent. Special orchestration games elicit more complex programs, but those are separate selected tasks. The open-weight models in the paper are accessed through Fireworks endpoints; their benchmark results are **not** measurements of a model bundled with or running locally in a target process. A prefill mode gave three open-weight endpoints very high fatal-error counts and near-zero resolved tasks on small diagnostic subsets; the paper attributes some errors to malformed executable output. That transport comparison is a warning about code-admission syntax, not a measured failure rate for all local models.

## Drexel implication

Spell demonstrates a research substrate where model output itself is executable and can alter later orchestration, closing a *component* gap between model text and executed code. It leaves target-payload authorship, version-qualified activation, same-process continuity, after-each remote results, endpoint-local model budget, and defender observation unmeasured for Drexel. A future benign protocol should keep orchestration-program changes distinct from changes to the served or remote-controlled code, and count only accepted active versions with independent result checks.
