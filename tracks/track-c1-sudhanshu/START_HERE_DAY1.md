# Day-1 Quickstart & Access Card — Sudhanshu Shekhar (`23035010297`)

**Cohort:** `CP00019` | **Track:** **Track C1: Security Firewall Lead** | **Entry Stream:** Objective `1`  
**Git Branch:** `track-c1-sudhanshu` (plus `track-c1-sudhanshu-obj1`, `track-c1-sudhanshu-obj2`, `track-c1-sudhanshu-obj3`) | **Owned Module:** `code/src/prompt_firewall.py`  
**Primary Exit Benchmark:** `Block >= 98%, FPR < 3%` — Firewall Interception & False Positive Rates (*OWASP Top 10 for LLM Applications (LLM01, LLM07, 2025)*)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`, Dept. of Biosciences and Bioengineering, IIT Guwahati) | **Programme:** Outreach Education and Skilling (OES), IIT Guwahati

---

## 1. Study Your Complete Self-Contained Textbook First (No External Handbooks Needed)
Open `self_learning/CP00019_Track_C1_Sudhanshu_Shekhar_23035010297_Self_Learning_Monograph.pdf` (or `.docx`). Every biological concept, mathematical derivation, hand-worked example, Python coding lab, debugging playbook, 36-week deliverable, and viva answer is inside that single volume.

## 2. Three Ways to Run Your Labs & Starter Code in Under 5 Minutes

### Way A — Zero-Install Browser Execution (Free Google Colab)
1. Open [https://colab.research.google.com](https://colab.research.google.com) (or click **Open in Colab** on the cohort Web Student Portal `docs/index.html`).
2. Upload `self_learning/CP00019_Track_C1_Sudhanshu_Shekhar_23035010297_Self_Learning_Labs.ipynb` and click **Runtime -> Run all**.

### Way B — Local Laptop Verification (`code/` inside this ZIP)
```bash
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -v
python3 src/prompt_firewall.py
```

### Way C — Official GitHub Branch & Pull Request Workflow
```bash
git clone https://github.com/Arpan-Nishu/CP00019-Autonomous-Discovery-GraphRAG-Compiler.git
cd CP00019-Autonomous-Discovery-GraphRAG-Compiler
git checkout track-c1-sudhanshu
python3 -m pytest -v code/tests/
```
- **Non-Overlap Contract Boundary:** Owns pre-ingestion PDF hidden-text sanitization and OWASP LLM01/LLM07 prompt-injection firewalling ahead of Track A1 and Track D.
- Commit only inside `code/src/prompt_firewall.py`, `code/tests/test_prompt_firewall.py`, and `tracks/track-c1-sudhanshu/`.
- Bring your updated `slides/CP00019_Track_C1_Sudhanshu_Shekhar_23035010297_BiWeekly_15Day_Meeting_Template.pptx` every 15 days.
