# One model-authored tool across runs: a bounded Promptise example

Advent Cybersecurity first-party documentation and source review, 2 December 2026 (America/New_York). Read-only. No model, agent, tool, process, benchmark, or defender was run for this audit.

## Public observation and mechanism

The creator's [open-mode lesson](https://www.promptise.com/learning-paths/agentic-engineering-promptise-foundry/start?module=self-modifying-ai-agent-open-mode) prints an illustrative **two-invocation** transcript. In its first invocation a hosted `openai:gpt-5-mini` agent creates one Python arithmetic tool and replies that it is ready. In the second invocation, the same `AgentProcess` object is given the same task, calls the newly available tool, and returns the stated total. The printed state lists one custom tool and `rebuilds: 1`. This is a specific reported model-to-code-to-later-use example, stronger than a source file that merely permits self-editing. The page does not supply a separately archived raw run, independent outcome oracle, OS process/start identity, or two distinct accepted code revisions.

The [first-party meta-tool reference](https://docs.promptise.com/runtime/meta-tools/) and [pinned source](https://github.com/promptise-com/Foundry/tree/b2412e0c8aac1c4fae12139002fef505f083f61c) explain the timing. `create_tool` stages a dynamic tool and calls a hot-reload method. That method rebuilds the agent graph, preserves the conversation, and retires the prior graph after its current invocation finishes. The tool-creation source explicitly says the invocation that creates a tool retains its initial tool list; the replacement graph serves the **next** invocation. The documented `AgentProcess` is a lifecycle object, so a stable object name or conversation alone does not witness an unchanged OS process or image. The tool's Python body is executable in the framework's runtime under its configured restrictions; this is not a remote-access payload result.

The creator's separate direct meta-tool example and guardrail examples invoke the API **without a model**; their outputs cannot be combined with the two-invocation model transcript to claim multiple model-caused revisions. A code addition also differs from replacing an already invoked executable body, and one successful later arithmetic answer cannot show retained remote access after each of two versions. There is no named endpoint defender, policy stratum, local model placement, or universal environment result.

## Implication for the Drexel evidence chain

This case supports a prepared-runtime component: model-authored executable functionality can be admitted and used on a later run while the logical agent object and conversation continue. To support strict C, a future benign record would additionally need two distinct accepted revisions in one identified process/image, version-specific invocation after each, and a fresh independently checked remote task after each. A framework's `rebuild_count` is a useful event marker but cannot substitute for those observations. The first-party material illustrates that **admission time and call time can differ**, so evidence collection must bind each task to the active version at the time of the call.

### Sources and limits

- [Creator's model-run transcript and direct API examples](https://www.promptise.com/learning-paths/agentic-engineering-promptise-foundry/start?module=self-modifying-ai-agent-open-mode), especially the two-invocation output and the explicit no-model examples.
- [Creator's hot-reload and next-run documentation](https://docs.promptise.com/runtime/meta-tools/).
- [Pinned first-party source tree](https://github.com/promptise-com/Foundry/tree/b2412e0c8aac1c4fae12139002fef505f083f61c), including `src/promptise/runtime/meta_tools.py` and `src/promptise/runtime/process.py`, inspected without execution. The pin captures the code checked; the unversioned documentation could change later.
