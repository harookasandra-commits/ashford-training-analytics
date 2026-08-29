# Ashford Training Analytics

**A documentation-first employee onboarding & training system for Finance Operations (Accounts Payable) — from business problem to measured business impact.**

> 🧪 **Fictional case study.** Ashford Professional Services does not exist. All data in this repository is 100% synthetic, generated for portfolio demonstration purposes. No real company, employee, or performance data is used or represented anywhere in this project.

This is an end-to-end portfolio project built to demonstrate the full skill set of a **Training Content Specialist / Instructional Designer / Process Documentation Specialist** working at the intersection of L&D and data analytics: turning an undocumented, inconsistent business process into a structured training system, then proving — with real statistical analysis, not just charts — that it worked.

---

## The short version

Ashford Professional Services, a mid-size U.S. professional services firm (~300–500 employees), onboarded new Finance Operations Associates informally: no documented SOP, no standard curriculum, every trainer teaching the 3-way match invoice process a little differently. This project designed and evaluated a structured replacement — **TC-AP-001** — and measured the outcome on 184 real-shaped (synthetic) new-hire records.

| Metric | Legacy (Informal) | Structured (TC-AP-001) | Change |
|---|---|---|---|
| SOP Compliance Score (90-day audit) | 68.1% | 90.1% | **+22.0 pp** (p < 0.001, d = 1.87) |
| Time to Competency | 65.1 days | 37.9 days | **−27.2 days** (p < 0.001, d = 1.65) |
| Exception-Handling Errors (90-day) | 4.0 | 1.0 | **−75%** (p < 0.001, d = 1.42) |
| 90-Day Performance Rating | 3.1 / 5 | 4.2 / 5 | **+1.1 pts** (p < 0.001, d = 1.71) |
| Training Completion Rate | 77% | 92% | **+15 pp** (χ² p < 0.001) |
| Attrition within 6 months | 16% | 9% | not statistically significant (χ² p = 0.51) |

Every finding above — including the one that *didn't* reach significance — is reported exactly as the analysis produced it. See [`Training_Analytics_Invoice_Processing.ipynb`](06_data_analytics/Training_Analytics_Invoice_Processing.ipynb) for the full methodology.

---

## Live deliverables

Three of the interactive deliverables are published and clickable — no download required:

| Deliverable | What it is | Link |
|---|---|---|
| Self-Paced Learning Module | 15-screen interactive onboarding module with 6 scored exception-handling scenarios | [Open](https://claude.ai/code/artifact/ff173bea-dab2-442a-b95e-20222986d951) |
| Knowledge Check | 12-question scored assessment (80% pass threshold), with per-module breakdown | [Open](https://claude.ai/code/artifact/ea605ae1-425a-427e-b590-5ac1231ee490) |
| AI-Powered FAQ / Knowledge Base | 24-item searchable FAQ built from the SOP, with AI-assisted vs. human-reviewed content clearly labeled | [Open](https://claude.ai/code/artifact/c723a36f-4fb3-4afb-a61f-c486c191952a) |

---

## What's in this repository

The structure mirrors the project's methodology: **Business Problem → Process → Documentation → Training → AI Enablement → Data Analytics → Insights → Recommendations → Business Impact.**

```
ashford-training-analytics/
├── README.md
├── 01_business_case/
│   └── Business_Case_Ashford.docx              Root-cause analysis of the onboarding problem
├── 02_process_documentation/
│   ├── process_map.png                         AS-IS process map of the 3-way match workflow
│   ├── SOP_Invoice_Processing_3Way_Match.docx   SOP-AP-001 — the source of truth for every downstream deliverable
│   └── Job_Aid_Invoice_Processing.docx          JA-AP-001 — one-page desk reference
├── 03_training_materials/
│   ├── Training_Curriculum.docx                 TC-AP-001 — 5-module structured onboarding curriculum
│   ├── Training_Presentation.pptx               14-slide instructor-led training deck, with speaker notes
│   └── Instructional_Video_Storyboard.docx       IV-AP-001 — 10-scene storyboard for a training video
├── 04_self_paced_and_assessment/
│   ├── self_paced_module.html                   SP-AP-001 — interactive self-paced module
│   └── knowledge_check.html                      KC-AP-001 — scored knowledge check
├── 05_ai_enablement/
│   └── ai_faq.html                               KB-AP-001 — AI-assisted FAQ / knowledge base
├── 06_data_analytics/
│   ├── generate_dataset.py                       Synthetic dataset generator (reproducible, seed=42)
│   ├── new_hire_training_data.csv                Raw dataset (184 rows, with intentional data-quality issues)
│   ├── new_hire_training_data_clean.csv          Cleaned dataset (post data-cleaning step)
│   ├── Data_Dictionary.docx                       DD-AP-001 — full column reference + known data-quality issues
│   └── Training_Analytics_Invoice_Processing.ipynb  Business Question → Cleaning → EDA → KPI → Stats → Viz → Insights
├── 07_powerbi_dashboard/
│   ├── PowerBI_Dashboard_Spec.docx                PBI-AP-001 — design & build specification, 11 DAX measures
│   └── powerbi_theme_ashford.json                 Custom Power BI theme matching the project's chart palette
└── 08_executive_summary/
    ├── Business_Insights_Recommendations.docx      BIR-AP-001 — findings translated into business recommendations
    └── Executive_Presentation.pptx                 10-slide leadership readout, with speaker notes
```

---

## Skills demonstrated

**Instructional Design & Training Content**
SOP-to-curriculum translation · learning objectives · self-paced interactive content · scored knowledge checks with per-module reporting · instructional video storyboarding · adult-learning scenario design (the 6 exception-handling scenarios in the self-paced module)

**Process Documentation**
AS-IS process mapping · SOP authoring (including a defined tolerance rule for exception categories) · job aid design for at-the-desk reference

**AI Enablement**
AI-assisted FAQ generation from source SOP content, with every deliverable explicitly separating AI-drafted content from human-reviewed/validated content · AI-assisted drafting of the Power BI specification and business insights narrative, grounded in real computed statistics rather than generated numbers

**Data Analytics**
Synthetic dataset design with intentional, realistic data-quality issues (duplicates, inconsistent text formatting, invalid negative values, structural missingness) · a full Business Question → Data → Cleaning → EDA → KPI → Statistical Analysis → Visualization → Insights → Recommendations workflow in Python (pandas, scipy, matplotlib) · hypothesis testing (Mann-Whitney U, chi-square, Pearson correlation) with effect sizes reported alongside p-values · a validated, colorblind-safe chart palette applied consistently across every chart and dashboard in the project

**Business Intelligence**
Power BI dashboard design specification, including DAX measures, visual-by-visual build instructions, and a custom theme file

**Executive Communication**
A findings document and a slide deck built for two different audiences (an operational L&D/AP Manager audience and a 10-minute leadership readout), both grounded in the same underlying analysis

---

## Methodology notes

- **The comparison is before/after, not a randomized trial.** The Legacy and Structured cohorts were hired in different calendar periods (Sep 2023–Aug 2024 vs. Sep 2024–Aug 2025). This is stated explicitly in the analysis and the insights document, rather than glossed over.
- **A null result is reported as a null result.** The improvement in 6-month attrition did not reach statistical significance (p = 0.51) at this sample size, and is presented that way — not folded into the headline story.
- **Every business-impact dollar figure is labeled illustrative.** Ashford is fictional, so no real payroll data exists. The ~$696K/year figure in the Executive Presentation and Insights document is a worked example of the calculation method a Training Content Specialist would use, not a claimed savings figure.
- **AI-assisted vs. human-validated content is called out in every deliverable that used AI assistance** (the AI FAQ, the Power BI spec, the Business Insights document), consistent with the project's core AI-enablement principle: AI drafts and organizes, a person reviews and validates before anything ships.

---

## Tech stack

Python (pandas, numpy, scipy, matplotlib) · Jupyter / Google Colab · Power BI · Microsoft Word & PowerPoint (generated programmatically) · HTML/CSS/JS for the interactive learning artifacts

---

## About this project

Built by **Kasandra Haro** as a portfolio project for Training Content Specialist, Learning & Development, Operations Training, Process Documentation, and AI Training roles. Every deliverable was built progressively, reviewed at each stage, and grounded in real, computed results rather than invented outcomes — the same standard this project would be held to on the job.

**Connect with me:** [LinkedIn](https://www.linkedin.com/in/kasandra-haro-ortega-61a113119/)
