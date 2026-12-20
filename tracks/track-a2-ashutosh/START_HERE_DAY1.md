# Day-1 Quickstart & Access Card — Ashutosh Yadav (`23035010693`)

**Cohort:** `CP00019` | **Track:** **Track A2: Graph Machine Learning & Subgraph Synthesis Lead** | **Entry Stream:** Objective `1`  
**Git Branch:** `track-a2-ashutosh` (plus `track-a2-ashutosh-obj1`, `track-a2-ashutosh-obj2`, `track-a2-ashutosh-obj3`) | **Owned Module:** `code/src/graphsage_scorer.py`  
**Primary Exit Benchmark:** `Hits@10 >= 0.75` — Inductive GraphSAGE Neighbor Aggregation (*Hamilton et al. (2017), NeurIPS (GraphSAGE)*)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering, IIT Guwahati) | **Programme:** Outreach Education and Skilling (OES), IIT Guwahati

---

## 1. Study Your Complete Self-Contained Textbook First (No External Handbooks Needed)
Open `self_learning/CP00019_Track_A2_Ashutosh_Yadav_23035010693_Self_Learning_Monograph.pdf` (or `.docx`). Every biological concept, mathematical derivation, hand-worked example, Python coding lab, debugging playbook, 36-week deliverable, and viva answer is inside that single volume.

## 2. Three Ways to Run Your Labs & Starter Code in Under 5 Minutes

### Way A — Zero-Install Browser Execution (Free Google Colab)
1. Open [https://colab.research.google.com](https://colab.research.google.com) (or click **Open in Colab** on the cohort Web Student Portal `docs/index.html`).
2. Upload `self_learning/CP00019_Track_A2_Ashutosh_Yadav_23035010693_Self_Learning_Labs.ipynb` and click **Runtime -> Run all**.

### Way B — Local Laptop Verification (`code/` inside this ZIP)
```bash
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -v
python3 src/graphsage_scorer.py
```

### Way C — Official GitHub Branch & Pull Request Workflow
```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout track-a2-ashutosh
python3 -m pytest -v code/tests/
```
- **Non-Overlap Contract Boundary:** Owns Neo4j/NetworkX graph topology (PageRank, Katz, Louvain), PyG GraphSAGE link prediction, and SubgraphContext emission into the locked HypothesisPlan contract bridge.
- Commit only inside `code/src/graphsage_scorer.py`, `code/tests/test_graphsage_scorer.py`, and `tracks/track-a2-ashutosh/`.
- Bring your updated `slides/CP00019_Track_A2_Ashutosh_Yadav_23035010693_BiWeekly_15Day_Meeting_Template.pptx` every 15 days.
