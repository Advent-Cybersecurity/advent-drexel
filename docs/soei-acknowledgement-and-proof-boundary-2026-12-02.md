# Soei: edit acknowledgement, subsequent checks, and their evidentiary limits

2 December 2026, Advent Cybersecurity. Source-only audit of Khan and Kumar, [*Soei: Structured Observability of Evidence and Intent for Multi-Agent AI Software Engineering*, arXiv:2610.39468v1.2](https://arxiv.org/pdf/2610.39468), Sections 9–11. We did not access the private session corpus or run its prototype, agents, code, or tasks.

## Measurement unit

The authors analyzed all 45 VS Code Copilot agent-mode sessions available on one developer's workstation over April–October 2026. Among 2,336 human-to-agent episodes, 893 had code edits; the author-defined episode ends at the next human prompt. The study classifies whether an *acknowledged* proof activity occurs after the last acknowledged code edit, rather than accepting a model's statement that a task is complete. Its proof category includes running an artifact, a local UI or HTTP probe, a build, smoke check, or a formal test. It is an observation of activity, not a correctness oracle (Sections 9.2–9.4, 11).

The final rule-based classifier labels 224/893 code-editing episodes (25.1%) as lacking a later check. A blind audit of 30 examples per final label gives 25/30 precision for “unverified” and 29/30 for “verified”; the authors' two-sided correction estimates 23.4% (reported 95% interval 17.1–35.7%) for this corpus. They separately report that 186/322 agent-completed, edit-backed to-dos (57.8%) had no recorded check between edit and completion. The to-do unit and episode unit differ. The source transcripts are private, so these are author-reported aggregate and sample-audit results, not independently reproduced rates (Table 7).

Of 3,548 edit requests, 40 were not acknowledged as successful. A request-only observer would misclassify those as applied changes. Even successful acknowledgement establishes a file operation, not loaded executable bytes or an invoked new body. The paper's cross-session links are path-level; it explicitly leaves content-digest lineage for future work. Its 10-minute handoff heuristic finds 6 of 24 lineage-linked session pairs, but those are development-session pairs, not continued process instances (Sections 10.3, 10.5, 11).

## Drexel boundary

The pilot supports separating **requested edit → acknowledged artifact → admitted active version → independent behavior check** in the Drexel record. It does not observe malware, local model placement, one process sustaining two active versions, or a fresh remote task after either revision. Its “verification” count cannot be reinterpreted as a code-correctness or retained-access rate. The one-developer, one-product sample and private corpus also preclude a population estimate of agent reliability.
