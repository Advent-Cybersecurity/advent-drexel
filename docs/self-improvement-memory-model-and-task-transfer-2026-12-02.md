# Self-improvement memory: selected transfer gains and model-dependent regressions

Advent Cybersecurity original-source audit, 2 December 2026 (America/New_York). Read-only review of [Yu et al., arXiv v2](https://arxiv.org/html/2611.18856). No model, harness, benchmark, process, endpoint, or defender was run.

## Study unit and reported results

The paper studies an **outer** agent-harness improvement loop. A proposer and selector use task feedback to change an executable harness across rounds; a fixed task-solving model executes selected benchmark tasks under each candidate. The proposed self-improvement memory (SIM) stores the diagnosis, edit, predicted and observed outcome, and model/benchmark/round provenance. After changing a benchmark or policy model, the authors compare carrying an evolved harness alone, a root-cause-only record, the full record, or starting cold. Each source and target optimization has ten rounds and up to five candidate proposals per round. Held-out tasks are kept from the proposer and selector (Sections 3–4).

The most direct **negative transfer** is a cross-model comparison on a fixed workspace benchmark: an Opus 5.5-evolved harness begins at 68.41 points when paired with Gemini 3.8 Flash, versus 73.89 for Gemini's seed harness. The source-evolved harness initially scores below the seed on all four tested domains. Continuing from the same inherited harness, full SIM reaches 84.75 on that workspace setting versus 73.42 for harness-only continuation; all four cross-model settings favor full SIM in the single reported optimization run per setting (Section 4.3.1, Table 6). These outcomes demonstrate model–harness interaction within selected compatible interfaces, not a universal transfer rule.

For the **repeated** coding comparison, ten independently evolved Terminus-2 source harnesses each seed paired ten-round continuations on Terminal-Bench 4, with or without SIM. SIM finishes higher in 9/10 pairs. Mean held-out score is 21.70 with SIM versus 19.33 without it, a reported mean paired advantage of 2.36 points (95% CI 1.05–3.68, paired p=0.003). The independent source run, **not** the task rollout, is the paired unit (Section 4.4, Table 3). Other domains have one optimization run per condition; their five rollouts per task estimate policy performance, not across-run improvement reliability. In a separate four-generation chain, continuation beats fresh optimization in two of the three later generations but ends 0.8 points lower in the last. The paper also reports that a selected accepted edit failed to repair its target tasks, so selection is not a guarantee of the intended fix.

## Relevance and limits for Drexel

This is evidence that an agent's executable scaffold can lose value when its **model or benchmark changes**, and that retaining the reason and outcome of previous edits can help the optimizer choose what to revise under certain controlled transitions. The measured transfer requires a shared executable harness interface. Model weights remain fixed within each setting; the study neither trains a custom local model nor measures a local model's footprint or coexistence with another resident program. Its candidates and held-out rollouts are separate evaluation episodes, not two executable revisions in one identified continuing process. No remote-access task or named endpoint defender is evaluated.

For future source assessment, model identity, task distribution, harness version, and score oracle should remain separate provenance fields. A gain on the source setting cannot be assumed to persist after a model or environment change; likewise, a better final score after several optimization rounds cannot be attributed to every intermediate accepted version. The study informs the **bounded E/K transfer question**, while the strict C chain remains unsupported by this record. The reviewed manuscript did not provide an inspected raw per-version resident-process/task ledger.

### Primary source

- Xin Yu et al., [*Self-Improvement Memory Enables Continual Recursive Self-Improvement*, arXiv:2611.18856v2](https://arxiv.org/html/2611.18856), especially Sections 3–4, Table 3, Table 6, and limitations.
