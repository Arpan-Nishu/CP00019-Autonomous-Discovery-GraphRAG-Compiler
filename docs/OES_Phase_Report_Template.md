# IIT Guwahati OES Capstone Report Template — Project CP00019

**Continuing Official Title (Keep Base Title Identical Across Phases I, II, III):**  
*Autonomous Scientific Discovery and Protocol Synthesis: An Agentic Graph-RAG Framework for Self-Driving Laboratories — Phase [I / II / III]*

**Student Name:** `<Full Name>` | **Roll No.:** `<2303501XXXX>` | **Track:** `<Track A1..D>`  
**Branch:** `<track-xx-name>` | **Programme:** B.Sc. (Hons.) in Data Science & AI (12 Credits)  
**Mentor:** Arpan Nishu (`n.arpan@iitg.ac.in`), Dept. of Biosciences and Bioengineering, IIT Guwahati  
**Programme Office:** Outreach Education and Skilling (OES), Mehta Family School of Data Science & AI, IIT Guwahati  

---

## 1. Phase Continuity & Prior Report Citation *(Mandatory for Phase II & Phase III)*
- **Prior Stage Cited:** *(Phase I students record baseline charter setup; Phase II cites Phase I (`v1.0-phase1`); Phase III cites Phases I and II (`v2.0-phase2`).)*
- **Measured Delta Since Preceding Phase:** Quantify graph `Hits@10`, OWASP `IR`/`FPR`, and `AST` compliance deltas.

## 2. Role Summary, AI vs. ML Boundary & Prerequisite Coursework
- Separate symbolic **AI** (`kg_schema.jsonld`, OWASP firewall, PubMed/ChEMBL rules, Python `ast` Bio-Linter) from statistical **ML** ($\mathrm{ML} \subset \mathrm{AI}$: SciBERT NER, GraphSAGE, QLoRA).
- Document per-tool **mathematical steps, merits, and limitations** plus completed online AI/ML coursework (`NPTEL ML`, `DeepLearning.AI NLP`, `Stanford CS224W`, `OWASP LLM Labs`).

## 3. Data Governance (Sourcing, Safety, Anti-Misuse & Segregation)
- **Sourcing:** Peer-reviewed PubMed/ChEMBL (`Class [A]`), Opentrons simulator runs (`Class [C]`), seeded red-team attacks (`Class [S]`).
- **Safety:** Offline container execution + SHA-256 verification.
- **Anti-Misuse:** Temporal splits preventing **unknowing leakage**; banning attack tuning on held-out red-team payloads blocking **knowing misuse**.
- **Segregation:** Physically separate raw quarantined PDFs, adversarial suite, training folds, and blind evaluation split.

## 4. Formal Equations, Hardware Safety Proofs & Simulator Evidence
- Include closed-form math with `Here ... denotes ...`, worked operational meanings, and citations (`Page 1999`, `Katz 1953`, `Blondel et al. 2008`, `Hamilton et al. 2017`, `Dettmers et al. 2023`, `OWASP 2025`).
- Attach `pytest -v` test verification logs and Opentrons dry-run simulator transcripts.
