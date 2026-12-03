# Classical mutation baseline: file evasion and behavior proxies

2 December 2026, Advent Cybersecurity. Source-only audit of Ling et al.'s [USENIX Security 2024 paper](https://www.usenix.org/system/files/usenixsecurity24-ling.pdf). MalGuise is an **LLM-free** search and binary-transformation study; it is a comparator for claims that AI newly enables polymorphic malware, not a Drexel prototype. No sample, model, endpoint, or defender was operated for this audit.

## Units and denominators

The authors' three academic classifier experiments use a held-out set of **10,000 Windows malware files** from a larger dataset. Their attack-success rate (ASR) conditions on files the target originally classified as malicious and asks whether the produced file is then classified benign. The paper's “mostly exceeding 95%” statement is condition-specific: at a 1% false-positive-rate threshold, its default MalConv result is **34.36%** with probability feedback and **31.41%** without it, while a selected variant reaches **97.76%** and **95.18%**, respectively. A high classifier ASR therefore cannot stand in for a general endpoint outcome.

The separate five-product comparison draws **1,000 testing malware files** and reports product-specific ASR values ranging from **11.29% to 74.97%** across the paper's base and selected variant. The products run as remote scanning targets in that evaluation. The record does not provide a configured, resident endpoint trial that joins sensor readiness, alert, enforcement, and retained task function. The range is not a chance of being undetected by any defender.

The claimed **over 91% semantics-preservation rate** comes from a **random 10% sample of already evasive generated files** for each academic target condition, not all proposed changes or all 10,000 starting files. The check compares original and modified API-call sequences in the **same Cuckoo sandbox**, using a similarity threshold calibrated from repeated original-file runs. The reported six condition values range from **91.68% to 93.45%**. The authors expressly say this empirical proxy cannot prove strict equivalence in every environment, and they leave dynamic-analysis evasion as future work. It also does not establish a remote-control command succeeding after a change. Its ratio should remain attached to that selected sandbox-observable cohort.

## Drexel consequence

Non-LLM search already produces diverse executable files with conditional file-classifier evasion. An AI contribution to Drexel would need a **matched comparator on the same finite host and task distribution**, followed by a joined record of model output, accepted active code version, one continuing process instance, and independent post-version task results. File diversity, static scanning, and same-sandbox API similarity measure distinct properties. This study has no endpoint-local model, no in-process serial update, and no two after-each remote tasks.
