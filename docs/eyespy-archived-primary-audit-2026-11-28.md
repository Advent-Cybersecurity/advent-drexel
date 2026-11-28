# EyeSpy archived primary-source audit

28 November 2026. Source-only review of HYAS's 13-page [*EyeSpy: Cognitive Threat Agent*](https://web.archive.org/web/20231008233626id_/https://www.hyas.com/hubfs/HYAS_EyeSpy_Proof_of_Concept.pdf), captured by the Internet Archive on 8 October 2023. The current HYAS PDF URL redirects away from the paper. The archived PDF inspected here had SHA-256 `05da2f4dd2db43ee55f5b68d9a98b54693b901348445564f85ce1e3e1b6ce7a6`. Pages 4–11 were checked in extracted text and rendered page images. No code or model was run.

## What the primary record supports

- **Model and adaptation unit.** Pages 4 and 7 say the demonstrator obtains generated C# source through the OpenAI API, compiles it into an in-memory assembly, and invokes a method in the current .NET runtime. This supports an API-assisted generated-module design; it is not evidence of a locally hosted model or an autonomously rewritten resident executable image.
- **Demonstrated behavior.** Pages 4–6 describe and illustrate process observation followed by generation of one audio-capture module. The page 6 console image says reflection succeeded. That is an author-provided example of a generated capability becoming callable, without an independently recorded task/result pair.
- **Repair mechanism.** Pages 9–11 describe and show a compile-error and runtime-exception retry loop in which a new source string replaces a rejected one. These pages document a proposed mechanism. They do not provide a time-stamped record of a failed version, corrected accepted version, and later second accepted version in one named process.
- **Scope of the claim.** Page 2 explicitly calls the proof of concept deliberately curtailed and not production-ready. Pages 3, 8, and 12 make evasion claims, but the paper supplies no defined defender stack, alert denominator, sensitivity result, or independent endpoint evaluation.

## Boundary for Project Drexel

The archived original is stronger than the previously accessible author summary for explaining the *mechanism*. It still does not establish Drexel's joined observation: two distinct model-caused executable revisions active in one identified continuing remote-access process, each followed by an independent remote task result. The screenshots do not identify the process across revisions, show a remote-control channel, or tie a result to each version. The evidence is therefore a component feasibility example, not a strict-case success or a measurement of non-detection.

The paper contains source-code screenshots and prompts; this audit intentionally records only the evidence boundary needed for feasibility analysis. Source contents are treated as data, not instructions.
