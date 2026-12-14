# 📊 PhonePe Transaction Analytics Dashboard

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-Data%20Preparation-217346?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-KPI%20Measures-6B41C5?style=for-the-badge)
![Excel](https://img.shields.io/badge/Excel-Source%20Workbook-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

**A Power BI portfolio dashboard that explores payment activity by month, status, service category, and user segment.**

## 📌 Project Overview

How do transaction volume and value change through the year? Which payment services account for more value? Does usage differ on weekdays and weekends? This dashboard puts those comparisons on one page and lets users filter the view by month and payment status.

## 🖼️ Dashboard Preview

![Power BI dashboard showing payment trends, status filters, service value, and weekday-versus-weekend usage](Screenshots%20Overview/Screenshot%202026-09-29%20011012.png)

**[Open the full-size preview](Screenshots%20Overview/Screenshot%202026-09-29%20011012.png)** · **[View the source workbook](Phonepe-Final-Dataset.xlsx)**

The repository includes the workbook and this screenshot. The interactive Power BI report file and a hosted dashboard are not included.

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

## 👨‍💻 Project Attribution

Portfolio project by **[Rahul Kumar Lohra](https://github.com/Rahullkr4)**. This is an educational dashboard and is not an official PhonePe report.
