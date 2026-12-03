# VirusTotal detection delay is not endpoint persistence

2 December 2026, Advent Cybersecurity. Source-only audit of Marchetto, [*On the antivirus detection delay and malware defense evasion techniques: a VirusTotal-based evaluation*, Journal of Computer Virology and Hacking Techniques (2026)](https://link.springer.com/article/10.1007/s11416-026-00663-8). This note does not retrieve malware samples or run code, AV, sandbox, endpoint, or defender tests.

## Distinct observation units

The paper has a small **in-lab** arm with four installed products, five isolated VMs, and 360 MalwareBazaar files. It measures file-scan verdicts under particular Windows 10, product, update, and network settings. The Windows Defender version is described as unsupported and detected one file; that result cannot characterize a current Windows endpoint. Some malware families in the mixed collection target Linux or other platforms, which further limits transfer from a Windows-only scan.

The **in-large** arm submits **7,623** collected files in one step and **1,298** in a separate longitudinal step to VirusTotal, inspecting 12 selected engines. The reported **up to 26.8%** undetected is a platform-verdict figure for this selected corpus and time. The longitudinal statement that about **5%** remain undetected beyond **23 days** describes continued absence of a selected engine verdict. It does not observe one file running or maintaining remote access for 23 days. Engines and signatures changed during the period, and the authors could not control the VirusTotal engine configurations.

For a separate sandbox-rule comparison, **3,507/7,623 (46%)** files triggered at least one considered crowdsourced IDS rule; **54%** did not. The authors explicitly identify competing explanations for the non-triggered group: environment detection, inactive or absent command infrastructure, failed execution from missing dependencies or platform mismatch, and short analysis time. They state that raw per-file network traces were unavailable to isolate the causes. Thus rule silence is not proof of successful evasion, absent telemetry, or a completed task. The paper supplies a malware-sample list for replication but no applicable Drexel version/process/remote-task/defender trace.

The large arm uses a VirusTotal consensus threshold, with the tested engine left out, as a proxy label rather than a verified ground-truth oracle. The study's associations between classified evasion techniques and delayed verdicts are observational across unlike malware families; they do not identify a causal effect of AI, local models, or serial code revision.

## Drexel implication

This source reinforces an explicit outcome hierarchy for any later bounded defender study: file-scan verdict, sandbox rule, endpoint telemetry, endpoint alert, enforcement action, and retained task function are separate observations. They require named product versions, policy state, collection readiness, a fixed observation window, and the same trial/version identifier. The study does not support “undetectable,” nor does it supply a detection probability for Project Drexel.
