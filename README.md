# AI Data Quality & RLHF Evaluation Analytics Dashboard

## Overview
Automated Python analytics pipeline and executive HTML dashboard tracking **AI model response quality**, **hallucination rates**, and **constraint compliance** across multilingual RLHF evaluation tasks (`PT-BR`, `EN`, `ES`).

## Key Metrics Tracked
- **Overall Model Pass Rate (%)** across 50 audited prompt-response evaluations.
- **Hallucination Detection Count** in factual verification tasks.
- **Negative Constraint Violations** in formatting and keyword-restricted prompts.

## Files Included
- `generate_dashboard.py`: Python script that processes quality metrics and builds the visual dashboard.
- `ai_quality_metrics.csv`: Structured dataset ready for BI tools (Power BI / Excel).
- `dashboard_qualidade_ia.html`: Interactive visual KPI report.
