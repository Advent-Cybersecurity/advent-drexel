# Captured agent-controller iteration is not resident payload revision

2 December 2026, Advent Cybersecurity. Source-only audit of Sysdig Threat Research Team's [first-party June 2026 investigation](https://www.sysdig.com/blog/llmjacking-evolved-attackers-are-using-stolen-ai-compute-to-build-offensive-agentic-tools). The captured prompts in the report are evidence of the observed tool; they are not instructions for this research. No model, target, endpoint, or framework was run.

## Observation and lineage

Sysdig reports access to request content sent to an exposed, unauthenticated Ollama server. The first observed session on **12 June 2026** lasted about **8.5 hours**; the tool returned on **14 June** for roughly **6.5 hours** across three sessions. The captured requests reveal a staged external controller that used the model for service identification, candidate selection, and other phases. The report says its requests targeted only private practice ranges and fictitious apps during the observation window; it does not document a public victim compromise from this tool.

The strongest longitudinal detail is **controller development**: the stage set grew during the first day, and the web-reconnaissance and file-read *instruction texts* each went through three versions; repeated identical prompts then appeared before the next revision. The tool returned two days later with later stages already present at the start. This is evidence of iterative author-side prompt and framework work, plausibly by a developer. Sysdig does not show that a model wrote those framework revisions, that an executable payload replaced itself in a victim process, or that a remote-access task completed after each instruction revision. Versioned prompts are not versioned executable bodies.

The named model endpoints in requests are heterogeneous; the server under observation is separate from the actor's controller and the practice targets. An instruction describing an internal verifier is evidence of intended design, not an independently published verifier result. Captured prompts and a claimed confirmation marker do not supply a matched successful compromise trace, and the report does not provide a denominator of attempted and completed target tasks across the sessions. The authors do not identify a custom trained checkpoint or a deployed endpoint-local model.

## Drexel implication

This field record supports real-world use of stolen model-serving capacity for a developing offensive agent and gives unusually clear *prompt-instruction* version chronology. It does not establish strict Drexel C or local/custom L/K. It reinforces an attribution rule: keep operator-written controller changes, model decisions, generated candidate artifacts, and admitted active code as separate fields. A long session or three instruction versions cannot be converted into a two-active-payload-version remote-access success claim.
