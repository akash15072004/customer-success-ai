# Customer Success AI Workflow

## Overview

This project simulates an AI-powered Customer Success Operations system for a B2B SaaS company.

The workflow is designed to support customer retention, expansion opportunities, issue management, quality assurance, and operational scalability across approximately 750 customer accounts.

The system demonstrates how AI workflows can be orchestrated end-to-end using structured operational data, lightweight automation, evaluation logic, and token-cost discipline within a fixed annual budget constraint.

---

# Architecture Overview

The workflow combines rule-based processing with AI-assisted reasoning to manage core customer success operations at scale.

The system performs:

- Account monitoring
- Risk prioritization
- Support issue routing
- Customer check-in preparation
- Quality review
- Targeted intervention planning
- Escalation handling
- Token usage tracking

The architecture is optimized for cost efficiency by reserving advanced AI reasoning for strategic workflows while using lightweight operational logic for repetitive tasks.

---

# Workflow Stages

1. Data ingestion
2. Account health review
3. Prioritization
4. Support ticket routing
5. Customer check-in preparation
6. Output quality review
7. Intervention planning
8. Escalation handling
9. Token reporting

---

# Dataset Used

The project uses the provided synthetic dataset:

- accounts.csv
- usage_events.csv
- support_tickets.csv
- call_notes.csv
- scheduled_checkins.csv
- junior_outputs.csv
- quality_standards.csv

These datasets simulate realistic SaaS customer success operational workflows.

---

# Project Structure

customer-success-ai/
│
├── data/
│   ├── accounts.csv
│   ├── usage_events.csv
│   ├── support_tickets.csv
│   ├── call_notes.csv
│   ├── scheduled_checkins.csv
│   ├── junior_outputs.csv
│   └── quality_standards.csv
│
├── outputs/
│   ├── run_1/
│   ├── run_2/
│   ├── run_3/
│   ├── run_4/
│   ├── run_5/
│   └── token_report.csv
│
├── prompts/
│   └── risk_prompt.txt
│
├── src/
│   ├── account_review.py
│   ├── prioritization.py
│   ├── ticket_handler.py
│   ├── checkins.py
│   ├── quality_review.py
│   ├── intervention.py
│   ├── token_tracker.py
│   ├── data_loader.py
│   └── llm.py
│
├── main.py
├── requirements.txt
├── README.md
└── session_log.md

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
cd customer-success-ai