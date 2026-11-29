# STEELHOOK: a later runtime phrase against the original experiment

28 November 2026, Advent Cybersecurity. This is a source-only audit of two **first-party Insikt Group** reports describing a researcher-built STEELHOOK variant. It does not reproduce the experiment or supply operational detection-evasion steps. The case was found outside the repository's frozen 31-case closest-component ledger, so its screening does not change that ledger's denominator.

## What each report says

| Publication | Claim-bearing content | What remains unshown |
| --- | --- | --- |
| [*Adversarial Intelligence: Red Teaming Malicious Use Cases for AI*, 19 March 2024, pp. 7–8](https://assets.recordedfuture.com/insikt-report-pdfs/2024/cta-2024-0319.pdf) | The authors submitted small STEELHOOK **source code** and associated simple string-based YARA rules to an LLM. Generated candidates passed through static-code, YARA, and sandbox-behavior validation, with errors returned for revision. The report says researchers avoided the tested simple string rules and explicitly did **not** test more complex YARA logic. | The report does not identify an LLM running inside STEELHOOK, an accepted candidate loaded into the same running process, two distinct active versions, an independent remote task after each, or a product alert outcome. It gives no trial denominator for a success-rate calculation. |
| [*2024 Annual Report*, 28 January 2025, p. 17](https://go.recordedfuture.com/hubfs/reports/cta-2025-0128.pdf) | A later annual summary says Insikt Group created a variant using an LLM to reason about its environment and make “in-memory code updates” to bypass YARA rules. It places the work among researcher proof-of-concept examples. | The summary offers no model transcript, artifact/version identities, process timeline, number of updates, after-update task results, or explanation of how its in-memory description relates to the 2024 source-generation and validation workflow. |

The two first-party statements need not describe exactly the same implementation or experimental phase; the later summary may refer to additional unpublished work. The accessible detailed method, however, is a **candidate-generation and validation loop** that ends in generated code. The later phrase alone does not establish that model-authored code became active in a continuing instance, let alone twice. Treat this as a *reported runtime assertion with missing lineage*, not as an observed Drexel chain. A broad claim that “Insikt demonstrated in-process serial AI revision” would exceed the published record.

## Feasibility relevance

The 2024 report is useful for one bounded point: source-level feedback can improve a small generated candidate against a **specified, simple rule family** while syntax and function preservation remain separate validation problems. That result cannot be transported to arbitrary defender stacks, live resident updates, or a remote-access payload. The 2025 summary makes the evidence problem especially clear: a compressed retrospective description can sound like an active in-memory mutation even when the linked methods do not expose a process or version trace.

This case should remain outside any calculation based on the [31 purposively selected prior cases](claim-chain-coverage-and-bottlenecks-2026-11-28.md), unless the ledger is deliberately expanded and every case is reclassified under the same extraction rules. It is an additional screened lead with a documented publication gap, not a negative trial or proof of absence.
