# Day-1 Quickstart & Access Card — Hitendra Kumar Dewangan (`23035010313`)

**Cohort:** `CP00019` | **Track:** **Track A1: Knowledge Graph Extraction Lead** | **Entry Stream:** Objective `1`  
**Git Branch:** `track-a1-hitendra` (plus `track-a1-hitendra-obj1`, `track-a1-hitendra-obj2`, `track-a1-hitendra-obj3`) | **Owned Module:** `code/src/kg_extractor.py`  
**Primary Exit Benchmark:** `Graph F1 >= 0.80` — Knowledge Triple Extraction F1 Score (*Beltagy et al. (2019), EMNLP (SciBERT); W3C JSON-LD 1.1*)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering, IIT Guwahati) | **Programme:** Outreach Education and Skilling (OES), IIT Guwahati

---

## 1. Study Your Complete Self-Contained Textbook First (No External Handbooks Needed)
Open `self_learning/CP00019_Track_A1_Hitendra_Kumar_Dewangan_23035010313_Self_Learning_Monograph.pdf` (or `.docx`). Every biological concept, mathematical derivation, hand-worked example, Python coding lab, debugging playbook, 36-week deliverable, and viva answer is inside that single volume.

## 2. Three Ways to Run Your Labs & Starter Code in Under 5 Minutes

### Way A — Zero-Install Browser Execution (Free Google Colab)
1. Open [https://colab.research.google.com](https://colab.research.google.com) (or click **Open in Colab** on the cohort Web Student Portal `docs/index.html`).
2. Upload `self_learning/CP00019_Track_A1_Hitendra_Kumar_Dewangan_23035010313_Self_Learning_Labs.ipynb` and click **Runtime -> Run all**.

### Way B — Local Laptop Verification (`code/` inside this ZIP)
```bash
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -v
python3 src/kg_extractor.py
```

### Way C — Official GitHub Branch & Pull Request Workflow
```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout track-a1-hitendra
python3 -m pytest -v code/tests/
```
- **Non-Overlap Contract Boundary:** Owns SciBERT named-entity recognition and ChEMBL/UniProt JSON-LD triple extraction feeding Track A2 (Ashutosh Yadav).
- Commit only inside `code/src/kg_extractor.py`, `code/tests/test_kg_extractor.py`, and `tracks/track-a1-hitendra/`.
- Bring your updated `slides/CP00019_Track_A1_Hitendra_Kumar_Dewangan_23035010313_BiWeekly_15Day_Meeting_Template.pptx` every 15 days.
