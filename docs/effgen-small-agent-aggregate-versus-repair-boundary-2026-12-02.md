# EffGen: mixed-benchmark agent gains versus repository-repair success

2 December 2026, Advent Cybersecurity. Source-only audit of Srivastava et al.'s [ICML 2026 proceedings record](https://proceedings.mlr.press/v306/srivastava26a.html) and [full author preprint, version 2](https://arxiv.org/html/2602.00887v2). We did not install the framework or run a model, benchmark, endpoint, malware, or defender.

## What the aggregate means

The main experiment samples **5,565 instances across 13 benchmarks** spanning arithmetic, algorithmic answer generation with a code tool, retrieval, memory, and question answering. Its 1.5B Qwen2.5 average rises from **34.28%** for the raw-model baseline to **47.44%** with the complete EffGen harness. The “code execution” category mainly asks the agent to compute or validate an answer with a Python tool; it is not repository maintenance. The general framework result supports the proposition that tool schemas, task routing, and context handling can materially affect small-model agent outcomes on these selected tasks. It does not estimate the probability of producing a safe live program revision.

The paper's separate reviewer-requested **SWE-Bench Lite** appendix is closer to repository repair. On 300 issues, the general, **non-Coder** Qwen2.5-Instruct 7B resolves **8/300** with EffGen versus **2/300** raw; the 14B resolves **13/300** versus **5/300**; the 32B resolves **17/300** versus **7/300**. The relative improvements are real within that reported setup, but their small absolute success counts and one benchmark cannot be converted to Drexel's serial two-change probability. Each issue is a fresh repository task, not a second revision in an already running process, and the paper does not report retained remote-access function after each live update.

## Placement and interpretation

The reproducibility appendix says the experiments used **NVIDIA A100 and L40S GPUs**; models through 14B fit on one A100 80 GB and the 32B arm uses two GPUs at FP16. Some auxiliary microbenchmarks name an A40 reference host. The paper supplies no complete ordinary-endpoint co-residency budget for the model, harness, application process, and defender. Its five-minute per-query timeout and tool-call limits define benchmark execution, not a measured live-update deadline or recovery cost.

For a later manuscript, use the 13-benchmark mean only as evidence about **agent harness sensitivity**, and use the SWE-Bench Lite counts to discuss the harder code-authoring boundary under this model family and setup. Do not transfer the 47.44% aggregate to code-revision capability, or treat the 8/300 result as a universal small-model ceiling: other coder-specialized models, scaffolds, and host budgets are different conditions. Neither arm observes accepted executable bytes, process continuity, or a version-bound remote task.
