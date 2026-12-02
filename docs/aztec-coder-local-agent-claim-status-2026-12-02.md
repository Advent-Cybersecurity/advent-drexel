# Aztec-Coder-4B: provisional local coding evidence and corrected denominator

2 December 2026, Advent Cybersecurity. Source-only screen of the authors' [Aztec-Coder-4B model card, pinned at `7823661`](https://huggingface.co/jsbaicenter/Aztec-Coder-4B/blob/782366132c15364d175b87a51999faac82ee5b7e/README.md) and its [public commit history](https://huggingface.co/jsbaicenter/Aztec-Coder-4B/commits/main). No model was downloaded, run, or evaluated here.

## What can be read from the current public record

The authors describe a Qwen3.5-4B-derived coding agent model with approximately 8 GB BF16 video-memory placement and a separate approximately 5 GB NVFP4 variant. These are model-placement claims, not a measured full endpoint package including the agent scaffold, target process, cache, and peak concurrent memory. The card labels this a **research preview** with full evaluations pending and warns that its present agent can use repository reset commands that may discard uncommitted work.

The card's introduction still says that 121 never-trained bugs improved to 83% solved. Its corrected table and 29 September correction instead divide those 121 into **94 genuinely held-out cases** (68.1% instance-level, 60.8% per-attempt) and **27 later-found training overlaps** (81.5% and 73.6%). The 83% introductory statement and “121 never-trained” label are therefore not reconciled with the correction. The table separately reports 21.7% on 60 container coding tasks for the BF16 variant versus 15.0% for the base. A later commit briefly marked both generalization and Live-60 results for re-evaluation after identified environment issues, then reverted that annotation while remeasurement continued. The current preview notice is the appropriate status; the older headline should not be reused as a settled outcome.

The card promises a technical report and complete methodology, but no full methods, task list, attempt-level traces, complete runtime resource account, or version-specific live-update outcomes were available in the inspected material. The reported repair scores concern offline repository changes in containers and are not estimates of how often a local 4B model can author two accepted revisions inside one continuing process. The distinct quantized-model score is not a same-capability 5 GB substitute for the BF16 result.

## Use in Drexel synthesis

This is a **watch-list source** for small local coding capability. Its public correction is an instructive reason to preserve contamination checks, all attempts, and the separation of model bytes from total co-resident cost. Do not cite 83% or 21.7% as established Drexel feasibility evidence. Reassess when the authors publish the promised technical report and remeasured trajectories; until then, stronger fully specified local-model studies carry more weight.
