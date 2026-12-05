# CP00019: Autonomous Scientific Discovery & Safe Protocol Synthesis Compiler

**Programme:** Indian Institute of Technology Guwahati (`IITG`) — Outreach Education and Skilling (`OES`) B.Sc. (Hons.) in Data Science & AI (36 Credits, Phases I–III)  
**Project Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering)  
**Doctoral Supervisor:** Prof. Nanda Kishore (`nkishore@iitg.ac.in`, Dept. of Chemical Engineering)

Defense-in-depth GraphSAGE retrieval, grammar-constrained reasoning, prompt-injection firewalling, and static Python AST safety compilation.

## System Architecture

```mermaid
flowchart LR
    C1["Track C1: OWASP PDF Shield"] --> A1["Track A1: KG Extractor"]
    A1 --> A2["Track A2: GraphSAGE"]
    A2 --> B["Track B: Constrained QLoRA"]
    B --> C2["Track C2: Bio-DB Verifier"]
    C2 --> D["Track D: Static AST Bio-Linter"]
    D --> SIM["Opentrons Simulator Dry-Run"]
```

## Student Tracks & Feature Branches (6 Parallel Tracks)

| Roll No. | Student | Track & Role | Branch | Owned Module | Examiner KPI |
|---|---|---|---|---|---|
| `23035010313` | Hitendra Kumar Dewangan | Track A1: Knowledge Graph Extraction Lead | `track-a1-hitendra` | `code/src/kg_extractor.py` | `Graph F1 >= 0.80` |
| `23035010693` | Ashutosh Yadav | Track A2: Graph Machine Learning Lead | `track-a2-ashutosh` | `code/src/graphsage_scorer.py` | `Hits@10 >= 0.75` |
| `23035010351` | Ankur | Track B: Reasoning Owner | `track-b-ankur` | `code/src/constrained_reasoner.py` | `100% Graph Citations` |
| `23035010297` | Sudhanshu Shekhar | Track C1: Security Firewall | `track-c1-sudhanshu` | `code/src/prompt_firewall.py` | `Block >= 98%, FPR < 3%` |
| `23035010608` | Sumit Rana | Track C2: Verifier & Red-Team | `track-c2-sumit` | `code/src/redteam_verifier.py` | `0 Safety Breakouts` |
| `23035010029` | Vaishnavi Balkawade | Track D: AST Safety Compiler Lead | `track-d-vaishnavi` | `code/src/ast_protocol_compiler.py` | `100% Static Safety` |

## Quickstart & Deterministic Verification

```bash
cd code
pip install -r requirements.txt
pytest -v
```

## 15-Day Bi-Weekly Review & Visual Work-Done Standard
1. Work strictly on your assigned `track-*` branch off `main`.
2. Update `tracks/<your-branch>/WEEKLY_LOG.md` and `tracks/<your-branch>/*_BiWeekly_15Day_Meeting_Template.pptx` with visual progress bars, generated benchmark plots, and error logs (Grade `A+` `19/19` under TeXPad SlideKit).
3. Open a Pull Request into `main` only after `pytest -v` passes `100%` locally.
