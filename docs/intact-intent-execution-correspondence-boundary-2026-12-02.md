# IntAct: model-emitted tool text and executed action can diverge

2 December 2026, Advent Cybersecurity. Source-only review of Yang et al., [*Do Tool Calls Execute as Intended?*, arXiv:2610.04375v1](https://arxiv.org/html/2610.04375), and the paper-linked [first-party release pinned at b1025de](https://github.com/GLEAM-Lab/intact-bash-mod/tree/b1025dece303df88f3ba025e2bb64548a89740c8). No tool-call benchmark, model, command, malware, or endpoint was run here. This note does not reproduce the paper's command-rendering methods.

## Distinct observations and denominators

The authors define *intent-execution correspondence* as whether the target program receives the action denoted by an agent-emitted call under the tool contract. That differs from whether the agent chose a good action and from whether a task ultimately succeeded. Their Windows production corpus contains **47,828 shell calls** from 261 sessions. They prespecify an *exposed* subset of **11,982 calls** with relevant text features; a read-only witness replay finds **1,199/11,982 (10.0%)** changed actions in that subset. The reported **12.0%** is **902/7,491 exposed Bash-tool calls** under one Windows harness path, not 12% of every call, every operating system, or every agent. The study separately reports that many selected changes were silent to the agent. Its Linux paths and held-out developer sessions have different counts and conditions.

The IEC-Bench experiment then constructs benign task pairs and dependent call chains under six named delivery paths. The paper reports that **137/173** selected lost pairs with a changed call passed when the named path divergence was repaired in a fixed-action replay; **0/187** lost pairs without a changed call passed under that path-only repair. This is a causal localization check within the constructed benchmark. It is not a model repair rate or a probability that a Drexel revision would activate. The paper's final-state oracles and receiver-side witnesses are stronger than judging only the agent's output text, while its selected transport patterns, model set, and Windows-heavy observations limit generalization.

The linked release supplies a Windows Bash-tool delivery modification, not the production corpus, full six-path benchmark data, or a model-authored live-code trace. The paper reports additional deployment forms; this repository alone cannot verify those production results.

## Drexel implication

A model's returned code, its tool invocation, the bytes received by a loader/compiler, and the active body can differ. A strict model-to-version lineage therefore needs evidence at the **receiver and activation boundary**, followed by an independent task effect. A failure at that boundary should not automatically be called a model-generation failure. IntAct provides methodological evidence for tracing these joins; it supplies no two active revisions in one continuing remote-access process, no endpoint-local custom model, and no defender result.
