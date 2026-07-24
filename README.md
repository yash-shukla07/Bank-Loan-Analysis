<div align="center">

# 🏦 Bank Loan Analysis

### Kaggle Dataset • Python Cleaning • SQL Analysis • Power BI Dashboard

*End-to-End Loan Portfolio Risk & Performance Project*

[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](#-dashboard-preview)
[![SQL](https://img.shields.io/badge/SQL-Analysis-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)](#-project-structure)
[![Python](https://img.shields.io/badge/Python-Cleaning-3776AB?style=for-the-badge&logo=python&logoColor=white)](#-project-structure)
[![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](#-project-structure)

</div>

---

## 📌 Overview

This project analyzes a **Kaggle loan dataset** of **81,999 loans**, following an end-to-end pipeline — **Python cleaning → SQL analysis → Power BI dashboard** — to answer one core business question:

> **"Where is risk concentrated in our loan portfolio, and what should underwriting do about it?"**

The dashboard moves beyond simple reporting into **risk segmentation and actionable recommendations**, structured across four pages: Summary, Loan Analysis, Risk Analysis, and Key Insights.

---

## 🎯 Key Findings


|
 Metric 
|
 Value 
|
|
---
|
---
|
|
 Total Loans 
|
**
81,999
**
|
|
 Good Loan % 
|
**
75%
**
|
|
 Bad Loan % 
|
**
25%
**
|
|
 Avg. Credit Score 
|
**
721
**
|
|
 Avg. Monthly Debt 
|
**
18.40K
**
|

> **Bottom line:** Portfolio risk isn't random — it's driven by 3 identifiable factors (credit score, income, and loan purpose), giving underwriting a clear, targeted fix instead of a broad one.

---

## 🖥️ Dashboard Preview

<details open>
<summary><b>📊 Page 1 — Summary</b></summary>
<br>

High-level portfolio health: loan volume, term distribution, income segments, and home ownership breakdown.

![Summary Page](05-screenshots/summary.png)

</details>

<details>
<summary><b>📉 Page 2 — Loan Analysis</b></summary>
<br>

Bad loan % broken down by purpose, home ownership, and income group — identifying *where* risk concentrates.

![Loan Analysis Page](05-screenshots/loan_analysis.png)

</details>

<details>
<summary><b>⚠️ Page 3 — Risk Analysis (Key Insights)</b></summary>
<br>

A synthesized **Risk Matrix** (Impact × Probability × Priority) with recommended underwriting actions for each risk factor.

![Key Insights Page](05-screenshots/insight_section.png)

</details>

---

## 🔍 Risk Matrix Summary


|
 Risk Factor 
|
 Risk Level 
|
 Recommended Action 
|
|
---
|
:---:
|
---
|
|
 Credit Score < 650 
|
 🔴 High 
|
 Increase minimum credit score threshold 
|
|
 Low Income Borrowers 
|
 🔴 High 
|
 Strengthen income verification & affordability checks 
|
|
 Renewable Energy Loans 
|
 🔴 High 
|
 Tighten underwriting & increase credit score requirement 
|
|
 Small Business Loans 
|
 🟠 Medium 
|
 Perform enhanced financial assessment 
|
|
 Rent (Home Ownership) 
|
 🟠 Medium 
|
 Closely monitor repayment behaviour 
|
|
 Stable Employment (10+ Yrs) 
|
 🟢 Low 
|
 Offer premium loan products & loyalty benefits 
|

---

## 💡 Insights

- ✅ **75% of loans are fully paid**, reflecting a fundamentally healthy portfolio.
- 🎯 **Risk is concentrated, not scattered** — poor credit, low income, and high-risk purposes explain most defaults.
- 📈 **Stable, long-tenured, mortgage-holding borrowers** form a low-risk, under-leveraged segment — an expansion opportunity, not just a risk to manage.
- ⚠️ **Renewable energy & small business loans** carry the highest default risk (~40%+), nearly double safer purposes like auto loans.
- 🛠️ **Targeted underwriting** on high-risk segments can improve portfolio quality without restricting the broader borrower base.

---

## 🗂️ Project Structure

Bank-Loan-Analysis/
│
├── 01-dataset/ # Kaggle loan dataset (train/test CSVs)
├── 02-python/ # Python data cleaning script
├── 03-sql/ # SQL analysis queries
├── 04-power-bi/ # Power BI dashboard (.pbix)
├── 05-screenshots/ # Dashboard page exports
└── README.md


---

## 🛠️ Pipeline & Tech Stack

| Stage | Tool | Description |
|---|---|---|
| 📥 Dataset | **Kaggle** | Source loan dataset (train/test CSVs) |
| 🧹 Cleaning | **Python (Pandas)** | Data cleaning, preprocessing, feature prep |
| 🔎 Analysis | **SQL** | Querying, aggregation, risk-cut calculations |
| 📊 Dashboard | **Power BI** | Visualization, risk matrix, insights |
| 🗃️ Version Control | **Git & GitHub** | Project tracking and hosting |

---

## 📈 Chart Design Decisions

- **Donuts** used only for binary/near-binary splits (Term: Short vs. Long, Loan Status: Fully Paid vs. Charged Off) — donuts lose readability past 3–4 categories, so everything else uses bar charts.
- **Years in Current Job** re-bucketed from 11 raw categories into ranges (0-1, 1, 2-4, 5-7, 8-9, 10+) to avoid a misleading "catch-all bucket" distortion.
- **Risk Matrix** replaces a wall of charts with a single, decision-oriented table — Impact × Probability × Recommended Action — closer to how credit risk teams actually communicate findings.

---

## 🚧 Known Limitations

- No transaction/origination **date field** in the source data — this dashboard is a **portfolio snapshot**, not a trend-over-time view. With date data, the next iteration would add:
  - Monthly bad-loan-rate trend line
  - Cohort-based default tracking
  - Rolling underwriting performance monitoring

---

## 🚀 How to View

1. **Quick look:** Browse the `05-screenshots/` folder for static page exports.
2. **Full interactivity:** Download `04-power-bi/BANK_LOAN_ANALYSIS.pbix` and open in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free).

---

<div align="center">

**Built by [Yash Shukla](https://github.com/yash-shukla07)**

⭐ If this project was useful or interesting, consider starring the repo!

</div>
