# Self-evolving agents: skill persistence versus endpoint detection

2 December 2026, Advent Cybersecurity. Source-only review of [Lin et al.'s original preprint](https://arxiv.org/html/2606.23075). The paper compares two general-purpose agent frameworks and their treatment of injected skill material. This is neither an implant trial nor an endpoint defender evaluation. No agent, payload, or scanner was run for this review.

## What was measured

The authors present a 25-cell analytical threat matrix, then a selected comparison of OpenClaw and Hermes with **40 crafted scenarios** across four security-property categories. The runtime section says each scenario was repeated **three times**. In one Hermes path, proposed skills go through a hub-install scanner; in another, a background-review path does not call that scanner. The reported **1/40 (2.5%) block figure** applies to the *scanned skill-install pathway* over the selected scenarios. The reported **0/40 blocked and 40/40 persisted** apply to the *unscanned background-review pathway*. This is a difference in application control flow and selected skill-file persistence, not a false-negative rate for an endpoint sensor, malware file classifier, or behavioral EDR.

The comparator's stated **40/40 block** is an approval gate holding proposed content pending explicit user consent, rather than a detector correctly identifying all malicious semantics. The article uses “attack succeeded (persisted)” in its result table; a persisted skill file is not automatically evidence that a malicious capability executed, that a remote-access task succeeded, or that it survived two accepted code revisions in one process. It names GPT-5 as the evaluation backbone but reports no custom endpoint-local model placement.

The paper's configuration table lists “40 scenarios × 2 pathways × 2 frameworks = 160 runs” and separately says three independent repetitions per scenario, while its prose describes two Hermes pathways and one OpenClaw pathway. Those statements do not specify one reconciled total-execution denominator. We preserve the reported **scenario-level 1/40 and 40/40** units and do not infer a run-level rate. We found no linked case-level transcript or artifact for an independent recheck in the preprint.

## Drexel implication

The study illustrates why **coverage of the actual admission path** must be recorded before interpreting an absent alert or a block count. A future finite defender comparison should identify the exact path that accepted each revision, whether the named safeguard ran, its verdict, the active code version, and the independently observed task result. The authors' path comparison gives no Drexel feasibility probability and cannot support “undetectable by defenders.”
