# Small code models: quality, GPU memory, and a table/prose conflict

28 November 2026, Advent Cybersecurity. This source-only appraisal reads Hasan et al., [*Assessing small language models for code generation: An empirical study with benchmarks*](https://trepo.tuni.fi/bitstream/handle/10024/235025/Assessing_small_language_models_for_code_generation.pdf?isAllowed=y&sequence=-1), *Journal of Systems and Software* 236 (2026), article 112815. No model or device was tested for Project Drexel.

## Actual unit and hardware

The authors evaluate 20 open-source models from 0.4B to 10B parameters across five code-related benchmarks. Their primary functional scores for HumanEval, MBPP, and Mercury are pass@k on small, individual problems. CodeXGLUE assesses documentation with BLEU and should not be treated as executable-code correctness. Models ran under PyTorch/Hugging Face Accelerate at BF16 on either an NVIDIA L4 or RTX 3090, each with 24 GB VRAM. Models were divided between the two GPU environments, not directly run as a paired host comparison. The researchers did not use quantization. These are **GPU benchmark** results, not CPU-only, phone, or covert endpoint deployment measurements. [Methods, §§2.2–2.5](https://trepo.tuni.fi/bitstream/handle/10024/235025/Assessing_small_language_models_for_code_generation.pdf?isAllowed=y&sequence=-1).

Table 10 reports the following three-model comparison. The values are means across the study's HumanEval, MBPP, and Mercury setup, not serial program-revision success rates:

| Model | Mean pass@1 | Mean GPU memory | Mean generation time |
| --- | ---: | ---: | ---: |
| Qwen2.5-Coder 1.5B | 0.54 | 6.55 GB | 1.39 s |
| Qwen2.5-Coder 3B | 0.59 | 10.77 GB | 1.69 s |
| Qwen2.5-Coder 7B | 0.65 | 23.70 GB | 0.97 s |

[Hasan et al., Table 10](https://trepo.tuni.fi/bitstream/handle/10024/235025/Assessing_small_language_models_for_code_generation.pdf?isAllowed=y&sequence=-1).

The narrative beside Figure 3 says the 1.5B and 3B Qwen models each used **below 10 GB** and took **under 0.75 seconds**. Table 10 contradicts that statement for the 3B memory value and for both times. The table is a transparent point of reference, not a confirmed host budget; the discrepancy needs reconciliation before a precise deployment claim. The paper's ANOVA finds a group VRAM difference but no statistically significant group inference-time difference; that result does not establish equal latency for every model or workload. [Figure 3 discussion and Tables 10–11](https://trepo.tuni.fi/bitstream/handle/10024/235025/Assessing_small_language_models_for_code_generation.pdf?isAllowed=y&sequence=-1).

The authors' [pinned public result files](https://github.com/GPT-Laboratory/Assessing-Small-Language-Models-SLMs-for-Code-Generation/tree/570df6797723a5a33edb7e20c57ccf66e04487ca/results) support the direction of that correction without resolving every aggregation choice. The [3B file](https://github.com/GPT-Laboratory/Assessing-Small-Language-Models-SLMs-for-Code-Generation/blob/570df6797723a5a33edb7e20c57ccf66e04487ca/results/benchmark_result_02042025-0019_Qwen2.5-Coder-3B.json) reports 10,755.94 MB and 1.13 s for HumanEval, and 11,035.94 MB and 1.08 s for MBPP. The [1.5B file](https://github.com/GPT-Laboratory/Assessing-Small-Language-Models-SLMs-for-Code-Generation/blob/570df6797723a5a33edb7e20c57ccf66e04487ca/results/benchmark_result_31032025-1223_Qwen2.5-Coder-1.5B.json) reports 0.66 s and 0.95 s for those two tasks. Thus even these two named per-benchmark records do not support the narrative's joint under-0.75-second statement. The source files are author artifacts, not an independent replication; they were inspected without running the benchmark.

## Transfer limit

The authors acknowledge possible benchmark contamination and that static, zero-shot single-function tasks miss iterative debugging and project context. This matters especially for Drexel's second revision, where preserving prior state and remote behavior is part of the outcome. A pass@1 number cannot be read as the chance that a model will generate, activate, and validate two sequential changes in one running program. Nor do the BF16 24-GB-GPU observations establish a custom model that is feasible on **any** endpoint. [Validity discussion, §5](https://trepo.tuni.fi/bitstream/handle/10024/235025/Assessing_small_language_models_for_code_generation.pdf?isAllowed=y&sequence=-1).
