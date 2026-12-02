# Formal analysis of self-modifying code: bounded detection scope

2 December 2026, Advent Cybersecurity. Source-only audit of Touili and Zhangeldinov's [author-hosted full paper](https://www.irif.fr/~zhangeldinov/papers/ltl_mc_smdpn.pdf) and the [2026 journal record](https://doi.org/10.1016/j.jlamp.2026.101150). The author PDF is a pre-journal version; this note uses its disclosed methods and does not assume that every detail of the later journal article is identical. No malware or detector was run here.

## Model and evaluation unit

The authors model concurrent self-modifying programs as self-modifying dynamic pushdown networks and check **single-indexed** linear-time temporal properties: a conjunction of properties over individual processes. Their direct algorithm tracks the currently enabled transition rules and spawned processes, avoiding an expensive generic translation for many randomly generated models. This is formal analysis of a specified transition system, not a runtime endpoint product and not a study of model-authored code.

The full paper's main timing table compares two algorithms on **random constructed models**, on a laptop with 8 GB RAM plus 2 GB swap. Some direct checks still take hours, and one takes over fifteen hours; the comparison's timeouts and out-of-memory outcomes are relative to the generic translation. The separate malware illustration selects three known/concocted concurrent self-modifying examples: variants of Mirai and Gozi plus a self-modifying generic backdoor. The authors construct system-call-based properties and report that their translation/model checker identifies the specified behavior, with the backdoor example taking about two minutes. They do not report a benign-negative cohort, an all-malware denominator, false-positive rate, operational alert rate, or a test of a deployed EDR configuration.

The paper's term **detection** means a result of checking analyst-specified behavior against an extracted formal model. Its scope depends on whether extraction captures the relevant code, state, and transitions and whether the property describes the behavior of interest. It is not evidence that all self-modifying code is observable or that a future AI-adaptive payload can be recognized online. Conversely, the selected demonstrations show that code mutation does not make program behavior analytically invisible in every setting.

## Drexel implication

Use this as a **classical formal-methods counterexample to categorical invisibility**, with its model and property assumptions intact. It supplies no model-causation trace, no two active revisions in one process, no independent remote result after either revision, and no quantitative defender-sensitivity estimate for Drexel. A later benign study could predeclare per-version client properties, but formal reachability alone would still need observed process and task lineage.
