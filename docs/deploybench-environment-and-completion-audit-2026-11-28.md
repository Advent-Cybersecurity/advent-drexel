# DeployBench: environment setup and independent completion checks

28 November 2026, Advent Cybersecurity. This source-only audit reads Wang et al., [*DeployBench: Benchmarking LLM Agents for Research Artifact Deployment*](https://arxiv.org/html/2606.05238), arXiv version 2 (30 August 2026). Its unit is a published research artifact deployed onto a fresh Linux VM. No agent, model, repository artifact, VM, or defender was run for Project Drexel.

## What the benchmark measures

The authors selected **51** publicly available research artifacts with a designated reproducible experiment: 25 AI/ML, 19 systems, and seven scientific-computing tasks. Each task starts from an Ubuntu 22.04 cloud VM without task-specific dependencies; Docker is disallowed. The stated setup has 16 vCPUs and 64 GiB RAM, with a 24 GiB NVIDIA L4 added for GPU tasks and no CUDA driver preinstalled. The corpus includes older repositories, language/ecosystem differences, and five QEMU/kernel tasks. It is a purposely selected research-deployment set, **not** a representative sample of endpoint environments. [§§3.1–3.3, 4.1](https://arxiv.org/html/2606.05238).

The authors first ran a reference deployment for every included task. After an agent stops or reaches its limit, a hidden two-layer verifier evaluates the **final VM state**: generic execution-failure checks followed by a task-specific, shortened run of the paper's designated experiment and output/runtime checks. The authors say all 51 reference setups pass. The success result therefore goes beyond an install command, import, build, or the agent's own RUNBOOK status, although it still covers a deliberately shortened target, not every possible research use. Failure *attribution* uses a separate LLM diagnostic; reported success rates use the verifier outcomes. [§§3.2–3.3](https://arxiv.org/html/2606.05238).

Five frontier hosted models were evaluated under one OpenHands scaffold, one model per 51-task row in the reported table. Their verified task success rates range from **7.8% to 51.0%**; the highest row is 26/51 and the next is 24/51. Across the 255 model–task cells, the paper reports **181 failures**. These percentages are specific to models, scaffold, infrastructure, selected artifacts, and verification targets; they do not estimate local small-model or adaptive-malware performance. The paper does not establish repeated-run uncertainty for a given model–task cell. [§§4.1–4.2 and Table 2](https://arxiv.org/html/2606.05238).

## Completion-judgment failure

Of the 181 failed runs, **102** were agent-terminated self-stops. The authors report **60/102** self-stops marked `SUCCESS` in the agent's RUNBOOK while failing the hidden verifier. Their case study shows a passing custom smoke test of a library while the designated experiment later fails because a required dependency was never installed. A check can be real yet target a weaker or different function. These are benchmark observations, not evidence that the hidden verifier is universally complete. [§5.3, Table 7, §5.4](https://arxiv.org/html/2606.05238).

The study's other useful separation is environmental. The authors attribute some task difficulties to driver, kernel, compatibility, and language-stack setup. Successful completion in one prepared environment cannot be carried over to an arbitrary endpoint with different policy, dependencies, or resources. Conversely, a failure to deploy a legacy scientific artifact is not evidence that a particular live code update cannot work. [§§3–5](https://arxiv.org/html/2606.05238).

## Drexel implication

For a future **benign** Drexel analogue, the paper supports recording the actual host conditions and using an independent, version-specific post-change task check. Self-reported completion, successful compilation, and a narrow smoke test should remain separate observations. DeployBench supplies no model-authored resident-code revision, continuing process lineage, remote-access task, endpoint product outcome, or inference budget for a small local model. Its rates cannot be pooled with the project's live-patching or malware case counts.
