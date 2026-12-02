# EXE-Bench: static detector comparison is not live endpoint visibility

2 December 2026, Advent Cybersecurity. Source-only reading of Andrea Ponte et al., [*EXE-Bench: Ranking the Tradeoffs of AI-based Windows Malware Detectors for Real-World Usability*](https://arxiv.org/pdf/2607.24177v1), arXiv:2607.24177v1 (27 July 2026). No sample, detector, defender, or model was run in this review.

## What is measured

The authors compare **30 research classifiers** that inspect Windows Portable Executable files statically. They standardize four measures: immediate classification, later-file classification, robustness to selected file perturbations, and CPU inference time. [Section IV](https://arxiv.org/pdf/2607.24177v1#page=4) trains on 749,986 retrieved labeled EMBER files dated 2017 or earlier, with an 80/10/10 random split; the later Speakeasy set contains 125,921 files. The reported leaderboard is an aggregate of the four chosen metrics, not an endpoint-alert or block rate.

The [robustness setup](https://arxiv.org/pdf/2607.24177v1#page=5) selects 5,000 *unpacked* files from the earlier test period and applies named byte-level perturbations. The authors describe these as functionality-preserving manipulations, but the inspected methods do not disclose an independent functional check after each generated variant. A classifier miss on those files is therefore not evidence that a modified program still performs its original task, much less that two active revisions retain a remote task in one process.

The [temporal setup](https://arxiv.org/pdf/2607.24177v1#page=4) bins the later set using PE timestamps, which can be altered. The authors explain that only 33% of the temporal files appeared in the queried VirusTotal metadata and that only 7% of those had a non-null first-seen date. They also report that 45% of considered first-submission dates fell after the dataset's stated collection date. Thus their later-file analysis is useful as a *timestamp-proxy* comparison, not a clean measurement of first appearance or a known deployment chronology.

The paper itself lists [static-only coverage and missing detector families](https://arxiv.org/pdf/2607.24177v1#page=10) among its limits. It does not observe behavior, sensor collection, analyst display, alerts, or enforcement in a configured EDR product. Its 30-model ranking is conditional on selected datasets, perturbations, scoring weights, and hardware; it is not a ranking of complete antivirus products.

## Drexel claim boundary

This benchmark reinforces the need to specify a detector, input unit, temporal proxy, and operating point before claiming improved or reduced detectability. It neither proves nor refutes the proposed universal “undetectable by defenders” claim. A later benign Drexel study would need a named endpoint product and policy, active-version lineage, a functioning post-revision task, sensor readiness, raw events, alerts, and blocks. Static PE perturbation results cannot substitute for those observations.
