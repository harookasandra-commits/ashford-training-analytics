"""
Synthetic dataset generator — Employee Onboarding & Process Training System
Finance Operations / Accounts Payable — Ashford Professional Services (fictional case study)

Generates new_hire_training_data.csv: one row per Finance Operations Associate
hired over a 24-month window, split into two cohorts:
  - Legacy (Informal)   : hired before the TC-AP-001 structured program launched
  - Structured (TC-AP-001): hired after launch

This is 100% synthetic data generated for portfolio/demonstration purposes.
No real company, employee, or performance data is used or represented.
"""

import numpy as np
import pandas as pd
from datetime import date

rng = np.random.default_rng(seed=42)

# ---------------------------------------------------------------------------
# Timeline: 24-month hiring window, program cutover at month 12 (Sep 2024)
# ---------------------------------------------------------------------------
START = pd.Timestamp("2023-09-01")
CUTOVER = pd.Timestamp("2024-09-01")   # TC-AP-001 launch
END = pd.Timestamp("2025-08-31")

months = pd.date_range(START, END, freq="MS")
OFFICES = ["Chicago (HQ)", "Denver", "Charlotte"]
OFFICE_WEIGHTS = [0.5, 0.3, 0.2]

records = []
hire_id_counter = 1000

for month_start in months:
    n_hires = rng.poisson(lam=7.5)
    for _ in range(n_hires):
        day = rng.integers(1, 28)
        hire_date = month_start + pd.Timedelta(days=int(day) - 1)
        cohort = "Legacy (Informal)" if hire_date < CUTOVER else "Structured (TC-AP-001)"
        office = rng.choice(OFFICES, p=OFFICE_WEIGHTS)
        hire_id_counter += 1
        records.append({"hire_id": f"FOA-{hire_id_counter}", "hire_date": hire_date,
                         "office_location": office, "training_program": cohort})

df = pd.DataFrame(records)
n = len(df)
is_legacy = (df["training_program"] == "Legacy (Informal)").to_numpy()
is_structured = ~is_legacy

# ---------------------------------------------------------------------------
# Training completion status
# ---------------------------------------------------------------------------
status = np.empty(n, dtype=object)
u = rng.random(n)
status[is_legacy & (u < 0.10)] = "Dropped"
status[is_legacy & (u >= 0.10) & (u < 0.22)] = "Incomplete"
status[is_legacy & (u >= 0.22)] = "Completed"
status[is_structured & (u < 0.03)] = "Dropped"
status[is_structured & (u >= 0.03) & (u < 0.08)] = "Incomplete"
status[is_structured & (u >= 0.08)] = "Completed"
df["training_completion_status"] = status
completed = df["training_completion_status"] == "Completed"

# ---------------------------------------------------------------------------
# Training completion rate (% of curriculum covered) & hours logged
# ---------------------------------------------------------------------------
df["training_completion_rate_pct"] = np.where(
    is_legacy,
    np.clip(rng.normal(72, 16, n), 25, 100),
    np.clip(rng.normal(96, 5, n), 60, 100),
).round(1)

df["training_hours_logged"] = np.where(
    is_legacy,
    np.clip(rng.normal(11.5, 5.5, n), 1, 30),
    np.clip(rng.normal(4.6, 0.7, n), 2, 8),
).round(1)

# ---------------------------------------------------------------------------
# Module-level knowledge check scores (0-100) — Structured cohort only.
# Legacy cohort has NO per-module scores: the 5-module curriculum and
# Knowledge Check did not exist yet. This is intentional structural
# missingness, not random — an authentic data-cleaning scenario.
# ---------------------------------------------------------------------------
module_cols = [f"module_{i}_score" for i in range(1, 6)]
hire_skill = rng.normal(0, 1, n)  # latent per-hire ability, correlates across modules

for i, col in enumerate(module_cols):
    noise = rng.normal(0, 7, n)
    base = 86 + hire_skill * 6 + noise
    scores = np.clip(base, 40, 100)
    scores = np.where(is_structured & completed, scores, np.nan)
    df[col] = np.round(scores, 1)

df["overall_assessment_score"] = df[module_cols].mean(axis=1).round(1)

# Legacy: a minority received a retrospective ad hoc quiz during a 2024
# audit review — most did not. Wide spread, lower average.
legacy_quiz_given = is_legacy & completed & (rng.random(n) < 0.55)
legacy_quiz_score = np.clip(rng.normal(69, 14, n), 30, 100)
df.loc[legacy_quiz_given, "overall_assessment_score"] = legacy_quiz_score[legacy_quiz_given].round(1)

# Knowledge Check attempts — Structured cohort only (KC-AP-001 did not exist for Legacy)
attempts = np.where(
    is_structured & completed,
    np.where(rng.random(n) < 0.83, 1, 2),
    np.nan,
)
df["knowledge_check_attempts"] = attempts

# ---------------------------------------------------------------------------
# Time to competency (hire date -> AP Manager sign-off), days
# ---------------------------------------------------------------------------
skill_effect = -hire_skill * 4  # higher skill -> faster ramp
df["time_to_competency_days"] = np.where(
    is_legacy,
    np.clip(rng.normal(64, 19, n) , 21, 140),
    np.clip(rng.normal(37, 7, n) + skill_effect, 18, 90),
)
df.loc[~completed, "time_to_competency_days"] = np.nan
df["time_to_competency_days"] = df["time_to_competency_days"].round(0)

# ---------------------------------------------------------------------------
# SOP compliance score (post-training audit sample, %), Exception error rate,
# 90-day performance rating — correlated with underlying skill + cohort
# ---------------------------------------------------------------------------
df["sop_compliance_score_90day"] = np.where(
    is_legacy,
    np.clip(rng.normal(68, 15, n) , 20, 100),
    np.clip(rng.normal(91, 6, n) + hire_skill * 2, 55, 100),
)
df.loc[~completed, "sop_compliance_score_90day"] = np.nan
df["sop_compliance_score_90day"] = df["sop_compliance_score_90day"].round(1)

df["exception_handling_errors_90day"] = np.where(
    is_legacy,
    rng.poisson(lam=np.clip(4.3 - hire_skill * 0.6, 0.5, None), size=n),
    rng.poisson(lam=np.clip(1.1 - hire_skill * 0.25, 0.05, None), size=n),
)
df.loc[~completed, "exception_handling_errors_90day"] = np.nan

df["new_hire_performance_rating_90day"] = np.where(
    is_legacy,
    np.clip(rng.normal(3.1, 0.7, n) + hire_skill * 0.15, 1, 5),
    np.clip(rng.normal(4.1, 0.5, n) + hire_skill * 0.2, 1, 5),
)
df.loc[~completed, "new_hire_performance_rating_90day"] = np.nan
df["new_hire_performance_rating_90day"] = df["new_hire_performance_rating_90day"].round(1)

# ---------------------------------------------------------------------------
# Attrition within first 6 months (more likely for Legacy / non-completers)
# ---------------------------------------------------------------------------
attrition_p = np.where(is_legacy, 0.16, 0.06)
attrition_p = np.where(~completed, attrition_p + 0.18, attrition_p)
df["left_within_6_months"] = rng.random(n) < attrition_p

# ---------------------------------------------------------------------------
# A few intentional messiness artifacts for the Data Cleaning step:
#  - a handful of duplicate hire_id rows
#  - a few stray whitespace / casing inconsistencies in office_location
#  - a few negative-impossible outliers in training_hours_logged (data entry)
# ---------------------------------------------------------------------------
dup_idx = rng.choice(df.index, size=3, replace=False)
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

messy_idx = rng.choice(df.index, size=6, replace=False)
df.loc[messy_idx[:3], "office_location"] = df.loc[messy_idx[:3], "office_location"].str.upper()
df.loc[messy_idx[3:], "office_location"] = " " + df.loc[messy_idx[3:], "office_location"] + "  "

outlier_idx = rng.choice(df.index, size=2, replace=False)
df.loc[outlier_idx, "training_hours_logged"] = df.loc[outlier_idx, "training_hours_logged"] * -1

df = df.sort_values("hire_date").reset_index(drop=True)

out_path = "/home/claude/project_output/analytics/new_hire_training_data.csv"
df.to_csv(out_path, index=False)
print(f"Wrote {len(df)} rows to {out_path}")
print(df["training_program"].value_counts())
print(df.head(3).to_string())
