# DecisionLab — Human–AI Decision Quality, Cognitive Load & Accountability (v1.0.0)

[![DecisionLab CI](https://github.com/anjaliyadav-pm/human-ai-decision-lab/actions/workflows/decisionlab-ci.yml/badge.svg)](https://github.com/anjaliyadav-pm/human-ai-decision-lab/actions/workflows/decisionlab-ci.yml)

Interactive behavioral research lab investigating how AI interface design affects **decision accuracy, appropriate reliance, overreliance on erroneous AI advice, cognitive load, and perceived accountability** in banking and enterprise operations—aligned with Anjali Yadav's M.Sc. Business Consulting research at Hochschule Furtwangen University.

🚀 **[Launch Interactive 6-Condition Banking Decision Experiment ↗](https://anjaliyadav-pm.github.io/human-ai-decision-lab/)**

## Experimental Conditions (Grounded in AI Overreliance Literature)

| Condition | Interface Design | Hypothesis Tested |
| :---: | :--- | :--- |
| **A** | Human-only baseline (no AI) | Baseline accuracy & decision latency |
| **B** | AI recommendation only | Measures automation bias / overreliance on flawed AI |
| **C** | AI recommendation + source evidence | Tests whether evidence citations improve error detection |
| **D** | AI recommendation + calibrated uncertainty | Tests whether explicit uncertainty curbs blind trust |
| **E** | Human initial judgment first → then AI advice | Cognitive forcing function to reduce anchoring bias |
| **F** | AI recommendation + mandatory independent review | Measures accountability vs. decision-time trade-off |

## Run Statistical Analyzer Locally
```bash
python3 tests/test_analyzer.py
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference projects built on personal hardware using **100% synthetic or appropriately licensed public data**. Domain workflows (Enterprise Cloud ERP, EU Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
