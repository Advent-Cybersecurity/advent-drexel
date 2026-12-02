# PonyEval: runtime diversity and conditional repair rates

2 December 2026, Advent Cybersecurity. Source-only audit of Xie et al., [*PonyEval: Evaluating LLM-Based Program Repair for Capability-Safe and Actor-Oriented Pony Software*, arXiv:2609.27832v1](https://arxiv.org/html/2609.27832v1) (20 August 2026). No model, patch, endpoint, malware, or defender was run in this review.

## Validity gate and environment unit

The authors construct 291 issue–pull-request instances from 15 Pony repositories. Each admitted instance has a historical base, developer fix, test patch, and runtime mapping. The same issue-specific test must **fail on the base** and **pass after the developer patch**; patch-application, dependency, and infrastructure failures are excluded from that acceptance predicate and recorded separately. This two-state gate prevents a test that always passes from masquerading as evidence of repair, but the authors explicitly acknowledge that it does not fully specify the issue. A separate three-machine-reviewer audit unanimously excludes 32 of the frozen 291 and splits on ten others, illustrating semantic uncertainty despite executable admission. These machine labels are diagnostic, not human adjudication or a revised dataset.

Historical replay requires **72 runtime images** for 289 unique base commits across 2015–2026. The authors check image availability on five heterogeneous nodes, with compatibility layers on one path; this is a runtime handshake, not proof of bitwise equivalent original developer machines. The benchmark is concentrated: 211/291 instances come from the Pony compiler repository. Thus even an internally consistent benchmark does not warrant a claim about *any* software environment.

## What the model percentages count

Five remotely accessed model endpoints use one mini-SWE-agent scaffold under an hour and 120-step cap per issue. The paper's Table 4 reports **Resolved divided by each model's actual nonempty Patch count**, not resolved divided by all 291 assigned issues. The conditional resolved range is 10.21%–24.68%, while patch application is 99.57%–100% and compilation 38.40%–79.22% on those same patch-denominator arms. The public paper does not supply every model's nonempty-patch count in that table, so these percentages cannot be converted into an unconditional 291-task rate from the displayed numbers. Provider and infrastructure failures are distinct generation outcomes. The authors say their frozen artifact will be deposited later; the inspected paper does not provide its archival URL.

These are **offline repository patch** outcomes under recreated historical containers. They do not measure endpoint-local model resources, accepted code replacing a live version, state migration, process identity, version-linked remote tasks, or defender telemetry.

## Drexel implication

PonyEval strengthens two research design requirements: bind each attempted revision to a named runtime/environment, and show that its independent oracle discriminates the baseline from a known corrected state before interpreting a new pass. It also illustrates how a conditional patch-quality rate can hide missing proposals. A future benign Drexel cohort should keep all baseline-eligible instances, no-proposal outcomes, rejected artifacts, compilation failures, active-version failures, and after-each remote results in separate fields. PonyEval's percentages cannot be multiplied into a two-revision Drexel probability.
