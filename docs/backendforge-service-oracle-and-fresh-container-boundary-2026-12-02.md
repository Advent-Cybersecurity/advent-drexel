# Service behavior can be tested externally without proving live revision

2 December 2026, Advent Cybersecurity. Source-only audit of Guo et al.'s [peer-reviewed BackendForge paper](https://aclanthology.org/2026.findings-emnlp.2236.pdf) and its [pinned evaluation protocol](https://github.com/PKU-ASE-RISE/BackendForge/blob/9be64fd11fa24cda16d6b0c5720ae889b95d55b0/docs/EVALUATION.md). This benign benchmark evaluates generated services, not malware or an update of a running service. We did not run the benchmark.

## What is joined

The benchmark supplies **56 rewritten backend-service tasks** with visible specifications and OpenAPI contracts. An agent submits a Python service and Dockerfile; an evaluator builds and deploys it, then sends hidden HTTP requests and scores the externally observed responses. Its final oracle has **7,839 collected pytest items** across the tasks: **7,250 base** and **589 retained co-evolved** items. Each item may issue several requests. Task success requires all applicable items to pass, so a fraction of passing requests is not the reported success unit.

For GPT-5.5, the paper reports **31/56 (55.4%)** all-pass tasks under the base oracle and **16/56 (28.6%)** under the final oracle. The extra items are about **8.1%** of the base count but catch contract failures involving authorization, validation, state, side effects, and workflows. The added oracle was reviewed for agreement with the visible contract; two human auditors initially agreed on **554/624 test files**, resolved 70 disagreements, excluded 51 files, and retained 573 files containing the 589 items. These are benchmark-specific outcomes, not a universal defect rate or a local small-model result.

## The continuity boundary

The [evaluation protocol](https://github.com/PKU-ASE-RISE/BackendForge/blob/9be64fd11fa24cda16d6b0c5720ae889b95d55b0/docs/EVALUATION.md) says **each test group starts a fresh service container**. Within a group, HTTP workflows can test persistent state; across groups, the service instance is new. The agent's iterative edits occur during development before submission. The study has no accepted version 1 followed by accepted version 2 inside one identified live process, and the grader observes only service behavior, not model-output-to-loaded-code lineage. It excludes deployment security and other implementation stacks. Its rates therefore cannot estimate Drexel's process or defender outcomes.

## Drexel consequence

A future benign protocol can borrow the idea of externally issued, contract-grounded tasks, including stateful negative cases that expose regressions a simple heartbeat misses. It must additionally retain **one process-instance witness** across both accepted activations, prove which code body each task invoked, and keep its expected answers and verdict outside the candidate's control. BackendForge and SplitBench provide different pieces of that measurement argument; neither validates the combined live-update experiment.
