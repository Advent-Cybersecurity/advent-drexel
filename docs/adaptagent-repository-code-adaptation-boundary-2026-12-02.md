# Model-assisted repository adaptation is one candidate patch, not resident revision

**Source checked 2 December 2026.** Rong et al., ["AdaptAgent: A Multi-agent, Domain-Guided Reasoning Framework for Code Adaptation," *Proceedings of the ACM on Software Engineering*, ISSTA 2026](https://dl.acm.org/doi/pdf/10.1145/3832284). This is a source-only reading of the published method and result; no program or model was run for this audit.

## Published task and outcome

The authors define a bounded code-adaptation task: given a Stack Overflow snippet and explanation, target repository, and specified adaptation location, produce a unified diff that integrates the functionality. Their GPT-4o-based framework separates intent summary, adaptation-policy checklist, planning, target-code context, and patch generation. An external compiler supplies feedback to the adapter until a limit or a compiling candidate. The *self-ordered changes* are hunks or planned edits within one final patch; that term does not mean a sequence of active versions of a running program (Sections 5–7).

The source dataset begins with 629 Java snippet samples and is filtered to **542 samples / 952 source-to-repository pairs**. The study has two different correctness oracles: **259** pairs in 201 set-up repositories with available developer test suites, and **693** pairs without tests judged by two human evaluators against the source, target context, and developer adaptation. The reported AdaptAgent outcomes are **65.2%** apply/build/all-tests success for the 259-case tested set and **62.3%** manual semantic correctness for the 693-case set (Section 9.1, Table 1). The abstract's **63.1%** is a combined headline across these different oracle types, not a single uniformly tested success rate. For the manual set the authors report 86.9% observed agreement and Cohen's κ 0.72. Their limitations identify Java/GPT-4o scope, missing tests, prompt dependence, and difficulty with multiple-hunk or unstated API migrations (Section 14).

The compiler loop can repair *syntactic* rejection before final scoring; available tests or human judgment supply the later functional oracle. The paper's linked anonymous project site was not accessible in this source pass, so no raw per-instance artifacts were checked. Its reported five repetitions and aggregate results should not be mistaken for two accepted revisions in one application instance.

## Drexel inference boundary

This is relevant to E only as a bounded project-context adaptation precedent: a model can propose a patch for a known Java repository and location, and some candidates pass available tests or human review. It does not measure detection, unknown-host transfer, endpoint-local inference, or complete installed footprint. The task starts from historical repository versions; no remote-access process remains running through two activations and no fresh remote task is checked after each. It therefore adds no observation to Drexel's joined C claim.
