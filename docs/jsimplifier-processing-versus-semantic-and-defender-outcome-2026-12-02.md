# JSIMPLIFIER: processing, syntax, meaning, and detection have different denominators

2 December 2026, Advent Cybersecurity. Source-only audit of Zhou et al.'s [NDSS 2026 paper](https://www.ndss-symposium.org/wp-content/uploads/2026-f2198-paper.pdf), the [author repository at commit `eaa72ae`](https://github.com/XingTuLab/JSIMPLIFIER/tree/eaa72ae63758957ac95b2f5e3391fefb96827987), and [Zenodo archive metadata](https://zenodo.org/records/17531662). The 3.0-GB archive and malware samples were not downloaded. No deobfuscator, model, endpoint, defender, or sample was run.

## Evidence units

The authors built an obfuscated JavaScript collection of **23,212 selected malicious** and **21,209 benign** files. The malicious set was selected after syntax filtering and content-normalized deduplication of a much larger corpus, then stratified by the authors' obfuscation score. It is not a random population estimate of all malicious scripts. The benign set includes **19,209** scored website files and **2,000** manually checked clean files. The paper describes a separate 1,296-file CombiBench comparison.

The deobfuscator combines preprocessing, static analysis and controlled execution; its optional LLM Humanizer changes identifiers for readability. Four outcomes must be kept separate:

| Reported result | Actual unit and limitation |
| --- | --- |
| **44,421/44,421 processed** | The large-scale comparison covers all selected malicious and benign files but expressly excludes the Humanizer. Processing and reduced entropy do not show correct meaning, a malicious verdict, or an alert. |
| **20/20 obfuscation techniques covered** | Selected capability examples across the authors' technique taxonomy. This is not a 100% success probability on arbitrary scripts or unseen obfuscators. |
| **400/400 correct in Table III** | A 100-benign/300-malicious detailed subset passes the paper's *syntactic* checks and manual review. Parser-valid output is narrower than behavior preservation. |
| **83/100 semantically consistent in Table III** | A separate 100-sample comparison uses graph measures and manual verification. The 17 inconsistent outputs include changed control flow, dependencies, API behavior, or computation; categories can overlap. It is not the same denominator as the 400 syntactic checks or 44,421 processed files. |

The paper's ablation also reports **5.66%** Halstead length reduction for the full pipeline on the real-world comparison, versus **88.20%** on CombiBench. These are different datasets; the large synthetic/benchmark simplification figure should not be described as typical of the field collection. The authors list cryptographic packing, custom interpreters and time-dependent decryption as out of scope. The GitHub tree exposes implementation source but no visible large raw result archive; Zenodo advertises a 3.0-GB archive that was not inspected in this source-only pass.

## Drexel interpretation

The study supports a bounded point: selected obfuscated scripts can yield analyzable content after automated processing, and a model can assist readability. Its outputs do not establish whether a named endpoint product collected, alerted on, prevented, or missed a live adaptive payload. Conversely, the 17/100 semantic mismatches caution against treating deobfuscated text as a flawless behavioral oracle. Neither the large file count nor the “100%” headline is a Drexel detection or invisibility rate. The paper contains no model-caused two-version executable lineage, continuing remote-access process, or independent task after each revision. A future defender evaluation must join an identified live version and task result to the actual sensor's collection, alert, and enforcement record.
