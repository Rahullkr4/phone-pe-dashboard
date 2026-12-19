# 📊 PhonePe Transaction Analytics Dashboard

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-Data%20Preparation-217346?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-KPI%20Measures-6B41C5?style=for-the-badge)
![Excel](https://img.shields.io/badge/Excel-Source%20Workbook-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

**A Power BI portfolio dashboard that explores payment activity by month, status, service category, and user segment.**

## ▶️ Live Dashboard

[![Open in Power BI](https://img.shields.io/badge/Open%20in%20Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/groups/7e19ada6-f303-432f-bc96-12535df8d21e/reports/23454bd8-77f6-4cbe-8501-76ce25d2dc19/021a985241a644299b6a?experience=power-bi)

Sign in with a Microsoft account that already has access to the report. If you don’t have access, you can still view the dashboard screenshot below.

## 📌 Project Overview

How do transaction volume and value change through the year? Which payment services account for more value? Does usage differ on weekdays and weekends? This dashboard puts those comparisons on one page and lets users filter the view by month and payment status.

## 🖼️ Dashboard Preview

![Power BI dashboard showing payment trends, status filters, service value, and weekday-versus-weekend usage](Screenshots%20Overview/Screenshot%202026-09-29%20011012.png)

**[Open the full-size preview](Screenshots%20Overview/Screenshot%202026-09-29%20011012.png)** · **[Download the original source workbook (21.3 MB)](https://github.com/Rahullkr4/phone-pe-dashboard/raw/refs/heads/main/Phonepe-Final-Dataset.xlsx)**

The repository includes the original workbook and this screenshot. Use the Power BI button above to access the interactive report. GitHub cannot preview this large XLSX file; download it directly and open it in Excel or Power BI Desktop. The [Dataset reference](Dataset) provides the workbook location and instructions.

## ✨ Key Features

| Dashboard area | Question it helps answer |
| --- | --- |
| **Transaction KPIs** | How many transactions are shown, and what is their total value? |
| **Monthly trend** | Do transaction count and transaction value peak in the same months? |
| **Service breakdown** | Which services contribute the most transaction value? |
| **Usage segments** | How does usage vary by age group or between weekdays and weekends? |
| **Filters** | How do the results change when the month or payment status changes? |

## 🏗️ Analytics Workflow

```mermaid
flowchart LR
    A["Excel source workbook"] --> B["Power Query data preparation"]
    B --> C["Power BI data model"]
    C --> D["DAX measures"]
    D --> E["Dashboard visuals and filters"]
```

## 🛠️ Tech Stack

| Tool | Role |
| --- | --- |
| **Microsoft Excel** | Source workbook |
| **Power Query** | Data preparation and type standardization |
| **DAX** | Transaction and value measures |
| **Power BI Desktop** | Dashboard layout, visuals, and slicers |

## ⚙️ Explore Locally

1. Download [`Phonepe-Final-Dataset.xlsx`](Phonepe-Final-Dataset.xlsx).
2. Open Power BI Desktop and select **Get Data → Excel workbook** to import it.
3. Use the [dashboard screenshot](Screenshots%20Overview/Screenshot%202026-09-29%20011012.png) as a reference to recreate the report. Start with transaction count and total value, then add a monthly trend and status filter.

## 🔍 Data quality and KPI validation

The original dashboard is preserved. A later enhancement adds a read-only Python workbook audit and a proposed KPI correction guide to make the analysis reproducible.

- [KPI audit and corrected DAX measure examples](docs/KPI_Validation.md): explains the difference between distinct users, successful transaction count and success rate, separate month-over-month measures, and weekday/weekend interpretation.
- [Workbook audit script](tools/audit_workbook.py): checks duplicate transaction IDs, missing fields, distinct users, status counts, invalid amounts and dates, and monthly volume.
- [Automated test](tests/test_audit_workbook.py): a small synthetic workbook validates the audit logic independently of the original data.

```bash
python -m pip install -r requirements-audit.txt
python tools/audit_workbook.py Phonepe-Final-Dataset.xlsx --inspect
python -m unittest discover -s tests -v
```

The test passed on synthetic data. The original workbook is too large for the repository file-reading integration, so full-dataset reconciliation remains to be performed locally after download. The live Power BI report has not been edited.

## 👨‍💻 Project Attribution

Portfolio project by **[Rahul Kumar Lohra](https://github.com/Rahullkr4)**. This is an educational dashboard and is not an official PhonePe report.
