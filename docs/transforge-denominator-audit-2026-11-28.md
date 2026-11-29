# TransForge: an aggregate-rate and unit-of-analysis audit

28 November 2026. Source-only review of [Minja and Ndibwile, *TransForge*, *Future Internet* 18(7), 356](https://www.mdpi.com/1999-5903/18/7/356). This is a genetic-algorithm study of selected, transformed artifacts, not a local-LLM or live process-revision study. No artifact, detector, or endpoint was tested for this audit.

The paper offers a useful conceptual warning: a changed static detection result is meaningful only when the candidate still performs its intended task. Its functionality checks vary by artifact category, however. [Methods §3.7](https://www.mdpi.com/1999-5903/18/7/356) says cross-site variants had structural checks without full browser execution, and the conclusion leaves deployed EDR products under realistic network conditions for future work. A VirusTotal engine count must not be described as an endpoint-wide non-detection result.

## Published numbers that do not reconcile

| Location in article | Published figures | Reconciliation problem |
| --- | --- | --- |
| [Table 8](https://www.mdpi.com/1999-5903/18/7/356#table_8-futureinternet-18-00356) category rows and overall row | Category zero-alert numerators 16, 16, 0, 7, 9, and 9; overall 53/75 | Category numerators sum to **57**, four more than the printed overall numerator. Category denominators sum to 75. |
| [Methods §3.2/3.6](https://www.mdpi.com/1999-5903/18/7/356#sec3-futureinternet-18-00356) and [Results §4](https://www.mdpi.com/1999-5903/18/7/356#sec4-futureinternet-18-00356) | 75 bases × three independent runs = 225 runs; results described as 75 evolutionary runs | The 75 may refer to selected best variants, but Results labels them runs. A run-level variation claim cannot be reconstructed without the run records. |
| [Table 4](https://www.mdpi.com/1999-5903/18/7/356#table_4-futureinternet-18-00356) and [Results §4](https://www.mdpi.com/1999-5903/18/7/356#sec4-futureinternet-18-00356) | 16 remote-execution bases in Table 4; 15 Python bases drawn from the earlier ShellForge study in Results | The relationship between the 16 category entries and the 15 reused observations is unexplained. |
| [Table 8 caption](https://www.mdpi.com/1999-5903/18/7/356#table_8-futureinternet-18-00356) and §4.1 text | Table describes 76-engine evaluation across categories; reused remote-execution result is described as zero alerts across 62 engines | The source does not show a common 76-engine evaluation for every category. |
| [Table 9](https://www.mdpi.com/1999-5903/18/7/356#table_9-futureinternet-18-00356) against Table 4 | Surveillance 8/8 structural and cross-site 8/8, while each category has nine bases in Table 4 | The missing items and their effect on the abstract's 94% functionality aggregate are not explained. Structural success also differs from observed task execution. |
| [§4.4/Table 11](https://www.mdpi.com/1999-5903/18/7/356#sec4-futureinternet-18-00356) | ANOVA on 75 evolved samples “grouped by category” reports F(4,70) despite six named categories | Five between-group degrees of freedom would normally be expected for six groups; the excluded or combined group is not identified. |

These are **internal reporting inconsistencies**, not proof that the underlying experiments failed or that a corrected result must have a particular value. The derived data are available only from the authors on request according to the article's data statement, so the published aggregate cannot be independently reconstructed here. We therefore do **not** adopt the abstract's 53/75 (70.7%) zero-alert or 94% functionality values as quantitative support for Project Drexel.

## Drexel boundary

The optimization is offline and uses genetic search rather than an LLM resident on the evaluated device. The article selects one best variant per base sample; it does not document two model-caused, accepted code revisions activated in one continuing remote-access process, retained process state, or an independently graded remote task after each version. It remains background evidence that transformation outcomes and correctness vary by category, with the numerical confidence limited by the published denominators.
