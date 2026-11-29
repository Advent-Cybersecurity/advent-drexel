# Shared-workload cost is distinct from isolated agent success

28 November 2026, Advent Cybersecurity. Source-only reading of Zhu et al., [*AOS-Bench: Can LLM Agents Manage Dynamic Workloads?*, arXiv v2](https://arxiv.org/html/2610.33178v2). No Project Drexel system, model, malware, or defender was run.

## What the study measures

AOS-Bench compares five model–agent-harness pairs on verified command-line tasks. In an individual condition each task runs separately; in a stream condition a persistent agent receives released tasks in a shared container and must manage intake and execution. The medium tier has ten workloads of ten tasks and the heavy tier five workloads of twenty. The authors target three repeats per workload and individual task. Eleven task variants with defective or unusable grading were excluded, leaving 87 and 79 scored slots of 100 in the medium and heavy tiers. Scoring uses independent final-artifact verifiers after the agent stops; it does not rely on the agent's self-reported completion.

Each stream container was provisioned four CPUs and an 8-GiB memory allocation. The authors state that this memory allocation was **not enforced** and that sampled demand could exceed it; post-overrun completions were instead denied credit. Model requests went through a gateway or direct service route outside the measured task container. The four-CPU/eight-GiB figures therefore describe the shared task workspace, **not** a local model's total memory or compute footprint.

Every evaluated pair lost **13.0–22.7 percentage points** of verified task success on heavy stream workloads relative to its own individual reference. This is a paired comparison within the selected tasks, not an estimate for malware or arbitrary endpoints. A policy intervention for one model–harness pair found that serial dispatch left **73.3% of heavy-tier released tasks unclaimed** within the four-hour per-request limit; fixed concurrency of two scored within four points of the best evaluated agent-managed policy on both tiers. Additional intake was not automatically useful: releasing all heavy tasks at once increased memory overruns and reduced verified delivery for the evaluated pair. Thus isolated task competence does not determine sustained delivery under a shared budget, and more work accepted is not the same as more work verified.

## Transfer limit for Project Drexel

The benchmark's tasks have no dependencies, deadlines, priority differences, remote-control function, or resident executable-code changes. Individual runs also differ from stream runs in filesystem sharing, task-pool interface, preamble, and aggregate resource opportunity; their gap cannot be assigned solely to scheduling. The heavy tier has only five workload clusters, and its task set overlaps the medium tier. Model–harness pairs differ in configuration and model-service route, so cross-system contrasts are not clean model-only comparisons.

For a later **benign** serial-revision study, this source motivates separate observations of (1) model inference placement and cost, (2) shared host resource demand, (3) accepted requests or proposed revisions, and (4) independently verified outputs from the current active version. It supplies no rate for model-caused resident revision and no evidence that a local model can fit beside a long-running remote service on ordinary endpoints.
