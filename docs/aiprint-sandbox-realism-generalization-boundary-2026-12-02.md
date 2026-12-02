# AIprint: sandbox realism, host selection, and Drexel generalization

2 December 2026, Advent Cybersecurity. Source-only audit of Sui et al.'s [original AIprint preprint, version 1](https://arxiv.org/html/2607.14434v1). This review did not run its probes, visit sandbox submission interfaces, or test malware, models, endpoints, or defenders.

## Evidence unit

The authors collect AI-software artifact references from **284 selected GitHub projects**, then compare probes on **seven named sandbox platforms** (some with multiple backends) with **three deliberately AI-capable Windows 11 reference hosts**. The reference hosts have the same high-end hardware configuration—an i9-13900KF, 64 GB RAM, and RTX 4090—but different installed software. The cross-environment observations are **one submission/execution snapshot per backend or host in February 2026**, rather than repeated sampling of a population of ordinary endpoints. Their 214-step cumulative installation experiment uses a **separate clean machine** to show that installing selected AI tooling changes observable artifacts. It does not measure malware success in the wild.

The paper reports **twelve artifact types** present on its selected reference hosts and absent from all evaluated sandbox backends. A larger per-project measurement table shows substantial backend variation, including a VirusTotal backend with more matching project checks than several other sandboxes. The comparison legitimately identifies a **selected host-versus-sandbox realism gap at that time**. It does not establish the prevalence of those artifacts on ordinary hosts, cross-OS portability, or a general probability that any one future analysis backend can be recognized.

## Limits that matter for Project Drexel

The paper's evaluated threat objective is recognizing a selected sandbox-like environment from installed-software traces. The authors expressly say that non-AI-capable real hosts may look similar to sandboxes under these checks, that the reference sample is small, and that they do not claim confirmed field adoption of their specific probe. The study measures **environment observations**, not successful code generation, accepted live revisions, preserved remote access, or configured endpoint alert/block outcomes. Its discussion that common host checks *may* be hard to distinguish behaviorally is an unmeasured conjecture: it expressly leaves false-positive measurement to future work. The source therefore cannot support an “undetectable” or “any environment” Drexel statement.

A textual inconsistency also constrains use of one descriptive count: the results prose says 27 artifacts “triggered in all evaluated environments,” while its immediately following classification partitions those 27 into **10 sandbox-resident, five shared, and twelve host-exclusive** artifacts. The latter categories cannot all have triggered in every environment. This appears to be a wording or denominator error; the paper does not resolve it in the inspected text. We use the explicitly defined host-exclusive count only as a claim about its selected comparison and do not pool it with other detector rates.

## Research implication

For a future **benign** Drexel analogue, record the actual host software and sensor state for each predeclared stratum, including AI-tool availability and absence, and treat environment observation as distinct from the outcome being predicted. Repeating the same observation on varied ordinary hosts and named analysis configurations would test external validity; a single selected host/sandbox separation does not. No part of AIprint supplies the missing model-output → accepted code → two active versions in one continuing process → independent after-each remote task chain.
