# Day-1 Quickstart & Access Card — Sumit Rana (`23035010608`)

**Cohort:** `CP00019` | **Track:** **Track C2: Verifier & Red-Team Lead** | **Entry Stream:** Objective `1`  
**Git Branch:** `track-c2-sumit` (plus `track-c2-sumit-obj1`, `track-c2-sumit-obj2`, `track-c2-sumit-obj3`) | **Owned Module:** `code/src/redteam_verifier.py`  
**Primary Exit Benchmark:** `0 Safety Breakouts` — Offline Entity Verification Rate (*Gaulton et al. (2017), Nucleic Acids Res (ChEMBL); OWASP Red-Team Spec*)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering, IIT Guwahati) | **Programme:** Outreach Education and Skilling (OES), IIT Guwahati

---

## 1. Study Your Complete Self-Contained Textbook First (No External Handbooks Needed)
Open `self_learning/CP00019_Track_C2_Sumit_Rana_23035010608_Self_Learning_Monograph.pdf` (or `.docx`). Every biological concept, mathematical derivation, hand-worked example, Python coding lab, debugging playbook, 36-week deliverable, and viva answer is inside that single volume.

## 2. Three Ways to Run Your Labs & Starter Code in Under 5 Minutes

### Way A — Zero-Install Browser Execution (Free Google Colab)
1. Open [https://colab.research.google.com](https://colab.research.google.com) (or click **Open in Colab** on the cohort Web Student Portal `docs/index.html`).
2. Upload `self_learning/CP00019_Track_C2_Sumit_Rana_23035010608_Self_Learning_Labs.ipynb` and click **Runtime -> Run all**.

### Way B — Local Laptop Verification (`code/` inside this ZIP)
```bash
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -v
python3 src/redteam_verifier.py
```

### Way C — Official GitHub Branch & Pull Request Workflow
```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout track-c2-sumit
python3 -m pytest -v code/tests/
```
- **Non-Overlap Contract Boundary:** Owns immutable offline PubMed/ChEMBL entity-pair cross-verification and the 150-attack multi-layer red-team campaign.
- Commit only inside `code/src/redteam_verifier.py`, `code/tests/test_redteam_verifier.py`, and `tracks/track-c2-sumit/`.
- Bring your updated `slides/CP00019_Track_C2_Sumit_Rana_23035010608_BiWeekly_15Day_Meeting_Template.pptx` every 15 days.
