# Local code-model retry and verifier boundary

28 November 2026, Advent Cybersecurity. Source-only audit of Galanti, Susskind, and Malach, [*Fewer Bits, More Tries: Recovering Capability Under Memory Constraints*, arXiv:2610.15372v1](https://arxiv.org/html/2610.15372v1), posted 11 October 2026. No model, malware, endpoint, or defender was tested for this note.

## What the study measured

The authors compare smaller or compressed code models with larger references under finite candidate budgets. They sample candidate programs, select with benchmark-visible or model-generated executable tests, and score the selected program on separate held-out tests. Their four task sets are HumanEval+ (164), MBPP+ (378), LiveCodeBench (175 selected problems), and BigCodeBench (1,034 retained after excluding references that failed the evaluation pipeline). The main candidate pools have 50 samples per task; results at smaller budgets are computed from those pools. This is independent program generation, not sequential revision of a running service.

On their B200/vLLM matched workloads, Qwen2.5-Coder-7B with eight benchmark-visible-test-selected candidates scored 77.8%, 89.4%, 27.5%, and 62.7% on MBPP+, HumanEval+, LiveCodeBench, and BigCodeBench, respectively. The 32B one-shot reference scored 77.9%, 85.1%, 27.1%, and 56.6%. These are task-set accuracies, not a general code-repair or malware result. The authors report the 7B eight-attempt workload as 1.3–5.9 times faster than the 32B one-shot workload across the four selected sets on B200, with different completion lengths and benchmark-specific ratios.

The model-memory calculation is weight bytes plus realized KV cache; it is not peak process memory. Their separate B200 process-memory sweep reports 11.55 GB for 7B AWQ4 at eight attempts and 73.02 GB for 32B bf16 at one attempt. Accuracy pools were produced at a different vLLM allocation setting; the low-memory sweep checks that configurations run rather than jointly remeasuring accuracy and resource use. Two 64 GiB Apple Silicon systems provide a distinct device check. At a fixed four-attempt one-bit 27B comparison, that configuration was slower than bf16 on the M3 Max but faster on the M5 Pro. The study itself rejects a universal retry threshold.

## The verifier is a separate constraint

When the authors replace benchmark-visible tests with model-generated tests, 7B AWQ4 at eight attempts is within 1.1–3.9 percentage points of the 32B one-shot benchmark reference across the four sets, but the selector remains weaker than public-test selection on some tasks. At 50 attempts on BigCodeBench, model-generated-test selection scores 53.5% versus 67.9% with public tests. At 500 attempts, the paper attributes part of the residual gap to generated tests giving the same outcome for correct and incorrect candidates; on 57% of its LiveCodeBench tasks, no correct candidate appeared even after 500 attempts. More sampling cannot recover an absent correct candidate, and a selector cannot distinguish outputs that its tests observe identically.

The reported runtime and energy comparisons include public-test selection and **exclude the generation and execution cost of model-generated tests**. Thus the study does not show that a compact model plus self-written verifier has the same complete local cost as the public-test setup. It also does not test serial patch admission, a continuing process, state migration, an independent remote task, or endpoint defenders.

## Drexel implication

Finite candidate retry is a conditional way to trade model memory for generation and verification work on a declared host and task class. It is most relevant to a bounded, independently checkable edit class. It cannot turn a weak or missing oracle into a reliable one, and its B200 or 64 GiB Apple costs cannot be transferred to an ordinary endpoint. For a future benign Drexel analogue, candidate coverage, independent version-discriminating verification, full proposal-to-acceptance resource cost, and after-each active function must be measured separately. This source adds a component constraint, not a completed strict Drexel case or a success probability.
