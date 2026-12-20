# Day-1 Quickstart & Access Card — Vaishnavi Balkawade (`23035010029`)

**Cohort:** `CP00019` | **Track:** **Track D: AST Safety Compiler Lead** | **Entry Stream:** Objective `1`  
**Git Branch:** `track-d-vaishnavi` (plus `track-d-vaishnavi-obj1`, `track-d-vaishnavi-obj2`, `track-d-vaishnavi-obj3`) | **Owned Module:** `code/src/ast_protocol_compiler.py`  
**Primary Exit Benchmark:** `100% Static Safety` — Static Safety Compilation Rate (*Python ast Standard Spec; Opentrons OT-2 API v2 Envelope*)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering, IIT Guwahati) | **Programme:** Outreach Education and Skilling (OES), IIT Guwahati

---

## 1. Study Your Complete Self-Contained Textbook First (No External Handbooks Needed)
Open `self_learning/CP00019_Track_D_Vaishnavi_Balkawade_23035010029_Self_Learning_Monograph.pdf` (or `.docx`). Every biological concept, mathematical derivation, hand-worked example, Python coding lab, debugging playbook, 36-week deliverable, and viva answer is inside that single volume.

## 2. Three Ways to Run Your Labs & Starter Code in Under 5 Minutes

### Way A — Zero-Install Browser Execution (Free Google Colab)
1. Open [https://colab.research.google.com](https://colab.research.google.com) (or click **Open in Colab** on the cohort Web Student Portal `docs/index.html`).
2. Upload `self_learning/CP00019_Track_D_Vaishnavi_Balkawade_23035010029_Self_Learning_Labs.ipynb` and click **Runtime -> Run all**.

### Way B — Local Laptop Verification (`code/` inside this ZIP)
```bash
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -v
python3 src/ast_protocol_compiler.py
```

### Way C — Official GitHub Branch & Pull Request Workflow
```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout track-d-vaishnavi
python3 -m pytest -v code/tests/
```
- **Non-Overlap Contract Boundary:** Owns deterministic Python Abstract Syntax Tree (AST) Bio-Linter, symbolic loop volume verification, Opentrons simulator execution, and Dockerized drop-PDF demo.
- Commit only inside `code/src/ast_protocol_compiler.py`, `code/tests/test_ast_protocol_compiler.py`, and `tracks/track-d-vaishnavi/`.
- Bring your updated `slides/CP00019_Track_D_Vaishnavi_Balkawade_23035010029_BiWeekly_15Day_Meeting_Template.pptx` every 15 days.
