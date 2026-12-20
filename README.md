# CP00019: Autonomous Scientific Discovery and Protocol Synthesis: An Agentic Graph-RAG Framework for Self-Driving Laboratories

**Programme:** Indian Institute of Technology Guwahati (`IITG`) — Outreach Education and Skilling (`OES`) B.Sc. (Hons.) in Data Science & Artificial Intelligence (`36` Credits across Phases I, II, and III)  
**Project Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Ph.D. Scholar, Roll No. `246106004`, Dept. of Biosciences and Bioengineering, IIT Guwahati)  
**Programme Governance:** Outreach Education and Skilling (`OES`), Mehta Family School of Data Science & Artificial Intelligence, IIT Guwahati  
**Interactive Student Learning Portal:** Open [`docs/index.html`](docs/index.html) (or GitHub Pages) for one-click Self-Learning Textbooks, Word exports, 15-Day Slide Templates, and **Google Colab** Interactive Python Labs.

> **Locked Planner Bridge (`CP00019`):** `code/src/constrained_reasoner.py` is pre-locked on `main` and `contracts/v1.0-freeze` as the mentor-maintained `SubgraphContext -> HypothesisPlan` contract bridge so all 5 student tracks execute end-to-end continuously.

## System Architecture

```mermaid
flowchart LR
    C1["Track C1: OWASP PDF Firewall"] --> A1["Track A1: SciBERT JSON-LD KG"]
    A1 --> A2["Track A2: Topology + GraphSAGE"]
    A2 --> BR["Locked Contract Bridge: Outlines HypothesisPlan"]
    BR --> C2["Track C2: Offline PubMed/ChEMBL + 150 Attacks"]
    C1 --> D["Track D: Static Python AST Bio-Linter + Simulator"]
    C2 --> D
```

## Student Tracks, Branches & Self-Contained 10-Chapter Textbooks (5 Non-Overlapping Tracks)

| Roll No. | Student | Track & Role | Git Branch | Owned Module | Exit KPI | Self-Learning Monograph & Colab |
|---|---|---|---|---|---|---|
| `23035010313` | **Hitendra Kumar Dewangan** | Track A1: Knowledge Graph Extraction Lead | `track-a1-hitendra` | `code/src/kg_extractor.py` | `Graph F1 >= 0.80` | [PDF](tracks/track-a1-hitendra/self_learning/CP00019_Track_A1_Hitendra_Kumar_Dewangan_23035010313_Self_Learning_Monograph.pdf) &middot; [Colab](https://colab.research.google.com/github/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler/blob/track-a1-hitendra/tracks/track-a1-hitendra/self_learning/CP00019_Track_A1_Hitendra_Kumar_Dewangan_23035010313_Self_Learning_Labs.ipynb) |
| `23035010693` | **Ashutosh Yadav** | Track A2: Graph Machine Learning & Subgraph Synthesis Lead | `track-a2-ashutosh` | `code/src/graphsage_scorer.py` | `Hits@10 >= 0.75` | [PDF](tracks/track-a2-ashutosh/self_learning/CP00019_Track_A2_Ashutosh_Yadav_23035010693_Self_Learning_Monograph.pdf) &middot; [Colab](https://colab.research.google.com/github/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler/blob/track-a2-ashutosh/tracks/track-a2-ashutosh/self_learning/CP00019_Track_A2_Ashutosh_Yadav_23035010693_Self_Learning_Labs.ipynb) |
| `23035010297` | **Sudhanshu Shekhar** | Track C1: Security Firewall Lead | `track-c1-sudhanshu` | `code/src/prompt_firewall.py` | `Block >= 98%, FPR < 3%` | [PDF](tracks/track-c1-sudhanshu/self_learning/CP00019_Track_C1_Sudhanshu_Shekhar_23035010297_Self_Learning_Monograph.pdf) &middot; [Colab](https://colab.research.google.com/github/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler/blob/track-c1-sudhanshu/tracks/track-c1-sudhanshu/self_learning/CP00019_Track_C1_Sudhanshu_Shekhar_23035010297_Self_Learning_Labs.ipynb) |
| `23035010608` | **Sumit Rana** | Track C2: Verifier & Red-Team Lead | `track-c2-sumit` | `code/src/redteam_verifier.py` | `0 Safety Breakouts` | [PDF](tracks/track-c2-sumit/self_learning/CP00019_Track_C2_Sumit_Rana_23035010608_Self_Learning_Monograph.pdf) &middot; [Colab](https://colab.research.google.com/github/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler/blob/track-c2-sumit/tracks/track-c2-sumit/self_learning/CP00019_Track_C2_Sumit_Rana_23035010608_Self_Learning_Labs.ipynb) |
| `23035010029` | **Vaishnavi Balkawade** | Track D: AST Safety Compiler Lead | `track-d-vaishnavi` | `code/src/ast_protocol_compiler.py` | `100% Static Safety` | [PDF](tracks/track-d-vaishnavi/self_learning/CP00019_Track_D_Vaishnavi_Balkawade_23035010029_Self_Learning_Monograph.pdf) &middot; [Colab](https://colab.research.google.com/github/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler/blob/track-d-vaishnavi/tracks/track-d-vaishnavi/self_learning/CP00019_Track_D_Vaishnavi_Balkawade_23035010029_Self_Learning_Labs.ipynb) |

## Day-1 Student Access & Verification

```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout <your-branch>
python3 -m pip install -r code/requirements.txt
python3 -m pytest -v code/tests/
```
