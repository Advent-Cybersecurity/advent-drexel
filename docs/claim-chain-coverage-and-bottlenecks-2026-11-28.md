# Where the public Drexel claim chain is thin

28 November 2026. This is a descriptive synthesis of the repository's **31 purposively selected closest component cases** from the [26 November ledger](../data/closest-case-claim-ledger-2026-11-26.json), re-extracted in four [case files](../data/README.md). The [reproducible count file](../data/claim-chain-field-coverage-2026-11-28.json) was calculated by [this read-only script](../scripts/summarize_case_field_coverage.py). Two additional cases in the first extraction are excluded because they were not part of the prior ledger. These are neither population estimates nor model, malware, or defender tests.

| Required field | Documented | Reported | Mechanism only | Not reported | Outside scope |
| --- | ---: | ---: | ---: | ---: | ---: |
| Model placement | 9 | 14 | 0 | 6 | 2 |
| Model-to-code authorship | 6 | 11 | 5 | 5 | 4 |
| Exact response-to-artifact lineage | 1 | 3 | 0 | 23 | 4 |
| Changed code activation | 10 | 6 | 8 | 0 | 7 |
| Process continuity | 1 | 7 | 7 | 8 | 8 |
| Two distinct active revisions | 2 | 1 | 1 | 15 | 12 |
| Independent remote result after each | **0** | **0** | 0 | 9 | 22 |
| Defender telemetry | 8 | 4 | 0 | 5 | 14 |

Every row has denominator 31. “Documented” is field-specific and bounded by the case's locator; it does not mean the complete Drexel hypothesis was documented. “Not reported” describes the inspected public record, not an observed failure or proof of absence. “Outside scope” can include strong benign live-update studies that never asked a remote-access question. The four extraction files were written at different times and differ slightly in granularity; the table aggregates their shared five status labels, not their underlying certainty into a single probability.

The contrast between **10 documented activation fields** and **one documented response-to-artifact lineage field** matters. Public accounts often reveal that executable material was loaded without publishing the exact model response that produced the accepted bytes. Conversely, a model-written source proposal need not be promoted, loaded, or selected for a real call. The [CL Agent case](live-update-evidence-chain-2026-11-27.md) is the one documented lineage case, but its first loaded version lacks a recorded function result. The [Kitsune and RSInfer cases](revision-placement-and-continuity-2026-11-27.md) support repeated live updates in benign software while leaving model authorship and remote-control results outside scope. The [EyeSpy primary audit](eyespy-archived-primary-audit-2026-11-28.md) supplies a reported model-to-code mechanism and one illustrated in-memory invocation, without a two-version accepted trace.

No case among the 31 has a documented *or reported* independent remote task result **after each of two model-caused active revisions in one identified continuing process**. This is a statement about the reviewed public evidence and the deliberately strict conjunction, not a claim that such a system is impossible, rare, or absent in undisclosed environments. It also means the row counts cannot be multiplied to infer an end-to-end success probability: they come from different cases, workloads, hosts, and observation regimes.

**Research priority:** Seek a source that joins exact model output, accepted artifact identity, active invocation, process/image identity, and two separately graded remote results on one time line. Treat model placement and defender observation as separately measured strata. Until then, the strongest publishable feasibility conclusion is component plausibility with an unmeasured joined outcome.
