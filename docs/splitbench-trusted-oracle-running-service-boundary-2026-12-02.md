# A protected grader still leaves the running-service question open

2 December 2026, Advent Cybersecurity. Source-only reading of Houlamy et al., [*Who Grades the Agent? Privilege Separation for Coding-Agent Benchmarks*, arXiv v1](https://arxiv.org/html/2611.27860). This is a benign coding-agent evaluation system, not a Drexel prototype or an evaluation we ran.

## What the study measures

SplitBench separates the agent's working environment, a fresh environment that runs candidate code, and a trusted grader holding protected expected answers. The authors converted **180 of 202** Terminal-Bench 2.0 and DeepSWE v1.1 tasks. For **1,374 paired comparisons on 175 tasks** that both graders completed, native and SplitBench verdicts agreed **1,356 times (98.7%)**. The comparison excludes five tasks whose live or environmental state could not be carried by copying files, seven comparisons rejected because of a conversion's symlink error, and another 19 comparisons for other reasons. The agreement fraction is thus conditional on the comparable, completed subset and is not a validation of every converted task.

The paper reports **429 qualification attacks** against converted tasks; native graders accepted **230** and SplitBench **none**. A separate adaptive campaign used **360 attempts** under limited- and full-knowledge settings. Of the **168 completed full-knowledge attempts**, SplitBench rejected **126 (75%)**; the remaining passes primarily exploited weak *upstream task tests* rather than forged the protected verdict. At least **34 of 180** converted tasks had a weak-test path in the authors' analysis. The 429 and 360 are different campaigns, not additive repetitions of one failure rate. The study's own conclusion is bounded to its converted tasks and attack budgets.

## Boundary relevant to Drexel

The authors explicitly say SplitBench does not yet grade a task whose result is a **running service**. File-copy evaluation and fresh test environments cannot, by themselves, prove that two code versions became active in one continuing process. Its trusted-oracle principle still applies: model-authored code and its process should not control the expected result, status recorder, or final verdict. But a future benign continuity study would require an external observer of the live process and independently issued after-version tasks, with candidate hashes and process-instance lineage. Adapting this principle to that setting would be new work; the paper does not validate such a protocol.
