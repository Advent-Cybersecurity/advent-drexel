# Edge-inference study: sustained decode versus complete local-agent cost

2 December 2026, Advent Cybersecurity. Source-only screen of Tummalapalli et al., [*LLM Inference at the Edge*, arXiv:2603.23640v2](https://arxiv.org/html/2603.23640). The disputed table values were cross-checked in the [v2 PDF](https://arxiv.org/pdf/2603.23640v2), not inferred from HTML conversion alone. We did not run its models, devices, code, or benchmarks.

## What was measured

The authors report one quantized Qwen 2.5 1.5B model on four different hardware/software stacks: Raspberry Pi 5 with a Hailo-10H, Samsung S24 Ultra, iPhone 16 Pro, and battery-powered RTX 4050 laptop. Each received one long-form prompt, with 20 consecutive greedy-decoding iterations and a one-second inter-iteration gap. Different framework templates produced different output lengths (564–1,789 tokens). The model stayed loaded; cold-start overhead was excluded from the steady-state throughput comparison. The Android result used a display-off, 2,048-token context and a 128-token prefill chunk, and the laptop was battery-limited. The study tested one device per platform and no code-repair or agent task (Sections 3–5).

This supplies a selected sustained-inference observation, not a complete local agent or co-resident payload budget. In particular, it does not measure code-repair quality, revision validation, retained state, tool execution, model-plus-host memory peak, or two version-bound outcomes in one process. The reported throughput and thermal differences cannot be attributed to hardware alone because the inference stacks and model formats differ (Section 5.4).

## Internal numerical checks

Two inconsistencies prevent adopting the paper's energy comparisons as quantitative Drexel evidence without underlying traces or clarification:

1. Table 1 lists the Raspberry Pi 5 plus Hailo-10H platform's approximate **idle** power as 3.5 W. Table 6 and the text describe the combined platform's **inference** power as 1.870 W, with an INA219 reading said to represent whole-system draw. A whole-system active average below that same platform's listed idle figure cannot be reconciled from the published measurement scopes. The idle value might be a different measurement or configuration, but the manuscript does not provide a bridge.
2. The authors define energy per decoded token as average power divided by decode throughput (Table 4). Their RTX 4050 table reports 34.12 W and 131.70 tokens/s, which yields approximately **259 mJ/token**. Table 9 indeed reports 0.259 W per token/s, but Tables 5 and 9 and the surrounding prose report **297.3 mJ/token**. These values differ by about 15% under the stated definition. Including the reported mean prefill time in the energy numerator would produce roughly **299 mJ/token**, close to the published figure; that is a plausible *inference*, not a calculation basis the paper specifies for this metric. The study also alternates between calling the RTX figure system-level and GPU-level draw (Tables 5 and 9; Section 5.4).

The arithmetic checks above are our audit of the published numbers, not a reproduction of its experiment. Other reported platform figures should likewise be treated as claims from one narrow setup. The arXiv search summary for an earlier version says the Android run terminated; **v2 instead says all 20 iterations completed** under its constrained configuration. This note uses v2 rather than the stale summary.

## Feasibility implication

Warm, single-prompt decode can run on several chosen edge stacks, and sustained throughput may diverge from peak throughput under a repeated workload. This is a component observation only. The study's inconsistent power scope and absent complete-loop measurements make it unsuitable for estimating the energy, latency, or detectability of a local model driving live code revision. A future benign measurement would separately record cold load, prefill/decode, tool and validation time, memory and power scope, and the resident host workload on one named configuration.
