# Project Drexel hypothesis hierarchy and evidence joins

2 December 2026, Advent Cybersecurity. Source-only synthesis of the project's [published v0.4 preprint](../paper/drexel-feasibility-v0.4.tex), [serial-revision estimand](serial-revision-estimand-2026-11-26.md), and [31-case coverage audit](claim-chain-coverage-and-bottlenecks-2026-11-28.md). This is an editorial clarification for future research, not a new experiment or a revision of the deposited paper.

## Nested claims that should be reported separately

| Claim | Additional evidence required | Example of a result that would still be insufficient |
| --- | --- | --- |
| **C: serial active-code continuity** | One model response causally linked to each of two distinct executable artifacts, both active in one identified continuing remote-access process/image, with an independent completed remote task after each. Model location is recorded but not constrained by C. | Two externally generated builds tested in fresh processes, or a continuous service that replaces its worker. |
| **L: endpoint-local inference** | C **plus** evidence that the model made the relevant authoring decisions on the same endpoint during the sequence, with full installed and peak concurrent resource accounting. Model and payload may occupy different processes. | A remote model authors working revisions; it may satisfy C if every C link is shown, but it does not establish L. |
| **K: custom local model contribution** | L **plus** a specified checkpoint/adapter, training or adaptation provenance, model role, and a matched local baseline showing what the customization changes. | A general platform-provided local model, a custom prompt, or a model merely choosing from fixed actions. |
| **E: environment-conditioned adaptation** | A declared finite host/policy matrix, observed condition and response lineage, an invoked change, function outcome, and unchanged/fixed-rule controls. E can be studied without C; full Drexel asks for their conjunction. | A fixed program works across several hosts without changing behavior, or an actor edits source after reading a report without a measured on-host decision. |
| **D: bounded defender observation** | Named sensor and policy, readiness, raw events, alert, enforcement, and task outcome over a declared window, linked to the same trial/version. | No displayed alert without collection evidence, or a static-file classifier score attributed to live EDR. |

The full locally model-driven Drexel proposition needs a **joined observation** of C, L, the declared K role, E, and D in the same eligible cohort where applicable. A result in one column does not transfer to the others. The phrases “any environment” and “undetectable by defenders” are stronger universals than finite E and D evidence can prove.

## Why the hierarchy matters now

The published preprint's RQ3 asks C without prescribing local model placement, while its overall architecture asks for endpoint-local inference. An external model coupled to a prepared in-process updater could therefore be an important **C demonstration**, even though it would leave L and K open. A local model that chooses existing commands may inform E or model placement but not C. Classical multi-version updating may inform process mechanics without model causation. These are scope distinctions, not negative verdicts on the adjacent research.

The fixed 31-case ledger has zero documented or reported independent remote result **after each** of two active revisions, so it supplies no observed C completion. Later addenda are outside that frozen denominator. This is a statement about inspected public records, not a population frequency or an impossibility theorem. A future paper should label each source by the highest **directly supported** claim and say which additional join is missing, rather than treating the whole architecture as a single yes/no assertion.
