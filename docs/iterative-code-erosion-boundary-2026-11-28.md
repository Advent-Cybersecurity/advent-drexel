# Repeated source edits and cumulative quality are not live revision evidence

28 November 2026. Source-only Project Drexel review. No model, software, endpoint, or defender testing was performed for this note.

## Primary study and cohort

[Orlanski et al., *SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks*, arXiv v2, 7 May 2026](https://arxiv.org/html/2603.24755v2) defines **36 hand-written software problems and 196 successive checkpoints**. At each checkpoint, an agent receives an evolving external specification and its *own previous source workspace*. The paper evaluates the **Python track** with fifteen coding agents and their native harnesses. A checkpoint runs in a **fresh Docker container**; the working directory persists, but the process does not. Each run has a two-hour wall-clock cap. [§2.2](https://arxiv.org/html/2603.24755v2#S2.SS2); [§3 setup](https://arxiv.org/html/2603.24755v2#S3).

The authors distinguish a strict pass of the current tests **and all earlier regression tests**, an isolated pass of current non-regression tests, and a pass of the explicit core checks. The strict score uses a fixed **196-checkpoint denominator**, with unrun checkpoints scored as unsolved. These are source-workspace revision outcomes, not active in-process code versions. [§2.4 and Table 1](https://arxiv.org/html/2603.24755v2#S2.SS4).

## Findings that bear on serial adaptation

- No evaluated run passed every checkpoint for any of the 36 problems. The highest reported strict score was **14.8% of the 196 checkpoint slots** for a selected model/harness run; the same run reached **28.1%** isolated success. The difference reflects loss on carried-forward obligations, not a measured probability of preserving remote access after a live update. [Table 1 and §3.1](https://arxiv.org/html/2603.24755v2#S3.SS1).
- Across the analyzed trajectories, the authors' **structural erosion** measure rose in **77%**, and their **verbosity** measure rose in **75.5%**. Erosion is the share of weighted complexity in functions above their chosen cyclomatic-complexity threshold; verbosity flags rule-matched or duplicate source lines. These are code-shape proxies, not a direct defect, concealment, or execution outcome. [§2.3 and §3.2](https://arxiv.org/html/2603.24755v2#S3.SS2).
- The authors compare their agent checkpoints with **473 sampled Python repositories** and report higher average erosion and verbosity for the former. Those repositories differ in project purpose, scale, history, and selection; this is a descriptive calibration, not a controlled agent-versus-human causal effect or a malware result. [§3.3](https://arxiv.org/html/2603.24755v2#S3.SS3).
- Quality-directed prompts lowered initial measured code-shape scores in the tested models, but the paper reports lower average strict correctness and about **12.1% higher cost per checkpoint** across the two prompt strategies it examined. The prompt interventions were limited to three selected models; they do not establish a universal cost/quality tradeoff. [§3.4 and Table 3](https://arxiv.org/html/2603.24755v2#S3.SS4).

## Drexel boundary

The value of this study is its **cumulative acceptance structure**: the next requested change is judged against both new behavior and earlier requirements. A future benign Drexel study should similarly report the candidate lineage, prior-function regression results after each accepted active revision, full resource cost, and failures or missing checkpoints in the original cohort. A model producing plausible edits at two points is insufficient if either edit breaks an earlier remote task.

The SlopCodeBench process is recreated for every checkpoint, its model is external to the target container, and its contracts are ordinary software tasks. It supplies no evidence of two model-caused code revisions becoming active in one continuing remote-access process, no version-linked after-each remote task, and no defender measurement. Neither the 14.8% strict score nor the erosion/verbosity percentages can be transferred as a Drexel success or detection rate.
