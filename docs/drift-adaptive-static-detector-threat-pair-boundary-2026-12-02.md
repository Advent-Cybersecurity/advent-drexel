# Drift-adaptive static detector robustness depends on the tested change class

Advent Cybersecurity source-only audit, 2 December 2026 (America/New_York), of [Li, Akil, and Bertino's original preprint](https://arxiv.org/html/2604.06599v1). No malware, transformed binary, detector, model, endpoint, or benchmark was run.

## Evaluation unit and denominator

The authors evaluate one research **static Windows PE classifier** adapted across five monthly target-test windows drawn from 2024 malware, with nine detector configurations and three calibrated false-positive operating points. Benign PE files have no collection timestamp in this study and are treated as temporally stable. Two different challenge classes are used: white-box feature-space perturbations and black-box binary transformations. These are separately defined attacks against the **classifier**, not measurements of a live EDR sensor, a resident process, or remote-access continuity.

The study deliberately computes attack success on a **common malware set**: for each month and operating point, samples already detected by *all* compared detector configurations. Its Table 2 common-set sizes range from **54 to 541** across the displayed cells. This improves like-for-like detector comparison, but the conditional rate does not equal the fraction of all malware, nor an operational endpoint bypass probability. Clean true-positive rate is reported separately on the full clean target-test malware set.

## What the results say

| Comparison in the paper | Bounded finding | Drexel interpretation |
| --- | --- | --- |
| Unhardened adapted classifier | The reported mean feature-space attack success is 100% at both tested strengths; the binary-transformation mean is 12.9% across the selected windows/operating points. | These are different challenge distributions against one research classifier. A feature perturbation may have no executable-file counterpart. |
| Matched defensive training | One feature-trained configuration reports 3.2% mean success under its weaker matched feature challenge; one binary-trained configuration reports 5.1% mean success against its matched binary challenge while retaining near-baseline clean TPR. | These are conditional mitigation results, not proof that other detectors would behave the same way or that a payload becomes detectable after two live revisions. |
| Cross-challenge checks | Binary-trained configurations remain at 100% feature-challenge success; feature-trained configurations generally do not improve the binary challenge. The stronger binary-trained arm drops mean clean TPR to 31.3% from the baseline 70.3% and costs 18.40 versus 0.24 reported hours per adaptation window. | Robustness and cost depend on the named threat–detector pairing. One selected evasion or detection percentage cannot be generalized to “undetectable” or “universally detectable.” |

The authors describe the binary transformations as functionality preserving based on their selected method, but this paper's classifier outcome is not an independently checked remote task for each changed file. The sampled changes are offline candidate files; no model writes two active executable revisions into one continuing remote-access process. The model under test is a **defender classifier**, not an endpoint-local payload LLM. The temporal update in this paper is retraining the detector over monthly data windows, not a payload updating itself.

## Use in the feasibility assessment

This study supports a narrow methodological rule for Drexel's D subclaim: state the defender, what it observes, how its threshold was fixed, the attack/change class, the trial denominator, and the separate clean-function and false-positive outcomes. Even a convincing classifier bypass does not establish absence of raw events, alert absence, endpoint prevention failure, or retained remote tasks. Conversely, one detector's success against a selected class does not disprove a different class. The manuscript's proposed multi-view ensemble is future work, not a measured result. A targeted search did not locate a first-party release of this study's complete code and run records during this review.

### Source locations

[Original preprint](https://arxiv.org/html/2604.06599v1): §§3.4 and 4.1 define the common set and dataset; Table 2 lists its cell sizes; Tables 3–4 report costs and averaged outcomes; §§4.4–4.6 discuss cross-challenge and clean-TPR limits; §5 labels the ensemble proposal as future work.
