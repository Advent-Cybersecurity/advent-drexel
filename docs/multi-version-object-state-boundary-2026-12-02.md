# Same-process code coexistence does not guarantee state coherence

2 December 2026, Advent Cybersecurity. Source-only review of Kasuya, Tanabe, and Masuhara, [*Multi-Version Objects: Mediating Object Access in Mixed-Version Programs for Python*](https://prg.comp.isct.ac.jp/papers/pdf/ppl2026-kasuya.pdf), PPL 2026 author paper. No code, model, process, benchmark, or endpoint was run for this note.

## Mechanism and measured scope

The authors study a real problem for long-lived programs: two versions of class code can coexist in one Python interpreter while callbacks, registries, and older references still point to objects with older structure or meaning. A field can keep its name but change units or semantics, so successful method dispatch alone may silently corrupt state. Their proposed multi-version object keeps one logical object identity and mediates accesses through version-specific representations and supplied state conversions.

The prototype is a restricted CPython source-to-source compiler for **classes**, with both versions compiled into the program **before execution**. Its version set is fixed during the evaluated run; adding a newly generated version during execution is listed as future work. Thus the paper demonstrates a selected mixed-version representation problem and a prototype response, not online model-caused code adoption.

The selected `rich` package history supplies **11** manually assessed non-method attribute changes across versions 14.0.0–14.3.1. Without the prototype's extra default-value and inactive-value-preservation provisions, **2/11** had bidirectional definable state mappings; with those provisions, **9/11** did, while two remain indeterminate in one direction. This is a small, chosen package history with manual semantic judgments, not a general transfer rate. On five no-reconciliation microbenchmarks, the prototype's reported throughput is roughly **0.25–0.41×** vanilla Python; a composed operation is about **0.32–0.35×**. Wider synthetic benchmarks show workload-dependent overhead, including frequent switching. These figures belong to this runtime and setup, not an ordinary endpoint budget for a local model plus payload.

## Drexel interpretation

The source supports treating **state compatibility** as a separate gate after a revised executable body is active. Process identity, code hashes, and a successful single call do not prove that old callbacks, cached objects, and in-flight work retained intended semantics. An independent task after each active version should therefore exercise the continuing state it claims to preserve. Because the prototype precompiles both versions and contains no model, remote-access workload, or defender trial, it supplies no direct evidence for Drexel C, L, K, or D and no end-to-end feasibility rate.
