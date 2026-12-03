# Elastic endpoint telemetry: collection surface versus detected revision

2 December 2026, Advent Cybersecurity. Source-only reading of Elastic Security Labs' first-party [*2025 State of Detection Engineering at Elastic*](https://www.elastic.co/pdf/elastic-security-labs-2025-state-of-detection-engineering-at-elastic.pdf), especially Section 2.2. No product, endpoint, code, model, sample, or rule was run.

## Reported observation surfaces

The report describes Windows kernel-derived call stacks and Microsoft-Windows-Threat-Intelligence event enrichment for selected memory operations in Elastic 8.8 and 8.11, and later AMSI event inclusion in 8.18. Its release chart distinguishes shipped additions from upcoming features with an explicit delivery disclaimer (report pp. 15–16). These are publisher descriptions of telemetry capabilities by product version, not a claim that every target host collects every such event.

For macOS, Elastic says it derived a dynamic-library-load event from filtered memory-map events, enriched with signing and hash fields. It then built a same-process sequence rule for a selected in-memory script-execution behavior and says it tested multiple tool implementations, with few false positives in its environment (p. 17). The report supplies no count of implementations, independent test cohort, sensitivity, or false-positive denominator for that specific rule. It does not test model-authored live revision.

The report also describes Linux file-integrity monitoring, audit and process data, and presents those as complementary sources rather than a single universal sensor (pp. 18–21). The Linux examples concern particular file or module events; they are not evidence that arbitrary process-local generated code would be collected or blocked.

## Drexel boundary

This source supports a **bounded visibility hypothesis**: on a named supported host with an enabled and ready module, a defender may collect events around some code-load, memory-change, file-change, or network actions, and a rule may correlate selected events by process. It does **not** establish whether a model-caused revision would generate those exact events, whether an alert or prevention would occur, or whether retained remote tasks would be visible. A same-process rule also cannot substitute for the experiment's independent process-instance and version witnesses.

The report's operational statements should not be turned into a product-wide sensitivity percentage. A future benign D record should pair actual version/module configuration and collection readiness with raw events, alert/enforcement decisions, and independently checked tasks on the same run. A quiet alert view alone would be incomplete evidence.
