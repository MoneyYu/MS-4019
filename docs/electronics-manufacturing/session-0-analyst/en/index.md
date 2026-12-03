---
layout: default
title: Session 0 - Analyst (English)
lang: en
---

# Session 0 - Analyst (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

Use **Analyst** in Microsoft 365 Copilot to turn a Q3 incoming quality control (IQC) and on-time delivery (OTD) audit into a prioritization brief. Allow **20–30 minutes**; no coding is required.

> Tailwind Traders and all audit data are fictional and for training only. Do not upload real supplier data. See the [electronics manufacturing scenario](../../index.md).

## Before you start

1. Download [Supplier-Quality-and-Line-Survey.xlsx](Supplier-Quality-and-Line-Survey.xlsx). Keep a local copy for the Excel check.
2. Open [Microsoft 365 Copilot](https://m365.cloud.microsoft). Try **Agents** in the left navigation. If it is missing, look under **More/All agents → Built by Microsoft**. Open **Analyst** and attach the workbook in a fresh conversation. Menus, access and file options vary by tenant and rollout.

## Scenario

Before the 12–14 October line-change and readiness window and **Peak Shipment Week (15–21 October)**, Supplier Quality needs to decide which issues to review first. The workbook spans four final assembly and test (FATP) plants: `TW-N1` Taoyuan, `TW-C2` Hsinchu, `TW-S3` Kaohsiung and `MY-P4` Penang. The lines are `L1-SRV` (AI Server Boards), `L2-NET` (5G & Networking), `L3-PWR` (Industrial Power), `L4-AUT` (Automotive Electronics) and `L5-EDG` (Edge & IoT Devices).

## Task 1 - Check the schema and grain

```text
Use only the attached workbook. Identify the data sheet, count data rows and columns, and list the column headers and units. Check whether Audit ID is unique, note blanks in the analysis fields, and explain what one row represents. Distinguish an audit record from an individual lot or a monthly supplier total. Check how OTD percentages are stored.
```

## Task 2 - Rank suppliers and chart the trend

```text
Across all plants and months, group by Supplier. Show the audit count and the simple row averages of Defect PPM, On-Time Delivery % and Lead-Time Variance Days. Do not weight by Lots Inspected or infer PPM from Rejected Lots. Identify the highest-PPM supplier, the lowest-OTD supplier and the highest-variance supplier, with their line codes. Chart average Defect PPM by supplier as a sorted bar chart. For VanguardOptics, calculate the three monthly PPM averages and plot July through September in order as a line chart. Report values to four decimal places without rounding the input rows.
```

## Task 3 - Check the relationship and summarize notes

```text
Across all audit rows, calculate Pearson correlation between the paired Lead-Time Variance Days and On-Time Delivery % values. Report the pair count and the coefficient to four decimals. Plot a scatter chart with variance (days) on X and OTD (%) on Y. Describe the association without claiming causation. Group IQC Notes into non-overlapping themes (stable, documentation / traceability, IQC containment, late delivery, and lens coating). Assign one theme per audit, show counts totaling the row count, and suggest two follow-up questions based on the notes.
```

## Task 4 - Verify in Excel

In the `Q3 IQC and Delivery` sheet, enter these five formulas in five separate blank cells outside columns A–L. The first three check VanguardOptics' overall and July average PPM and Pearson correlation for the same paired rows. The last two check VanguardOptics' totals for Lots Inspected and Rejected Lots. Use your Excel list separator if it expects semicolons instead of commas.

```text
=AVERAGEIFS($I$2:$I$361,$F$2:$F$361,"VanguardOptics")
=AVERAGEIFS($I$2:$I$361,$F$2:$F$361,"VanguardOptics",$B$2:$B$361,"2026-07")
=CORREL($K$2:$K$361,$J$2:$J$361)
=SUMIFS($G$2:$G$361,$F$2:$F$361,"VanguardOptics")
=SUMIFS($H$2:$H$361,$F$2:$F$361,"VanguardOptics")
```

Column J stores percent points, so an average of `60.8889` means `60.8889%`; do not apply Excel's percentage display format to that raw value. Compare all five formula results with the reference values below: use four decimals for the PPM averages and the correlation, and whole numbers for the lot totals.

## Expected result

| Check | Reference result |
|---|---|
| Data grain | **360 audit rows** and **12 columns**; one audit record per unique Audit ID, with a supplier, plant, line and month |
| Highest average Defect PPM | **VanguardOptics**, `L2-NET`: **3376.7222** |
| Lowest average OTD; highest average lead-time variance | **NovaCap**, `L4-AUT`: **60.8889%** and **9.6111 days** |
| VanguardOptics average PPM | **Jul 2104.4167 → Aug 3381.0000 → Sep 4644.7500** |
| Pearson correlation | **-0.9301**, using 360 paired audit rows |
| VanguardOptics lot totals | **1,482** Lots Inspected; **49** Rejected Lots |
| IQC note themes | **261** stable, **39** documentation/traceability, **12** IQC containment, **36** late delivery, **12** lens coating |

The bar, line and scatter charts should tell different stories: supplier ranking, a worsening monthly PPM trend and a negative association between variance and OTD.

## Boundaries

There are no purchase-unit prices, warranty-claim costs or live manufacturing execution system (MES) data in the workbook. Do not invent costs, claim real-time production status or treat correlation as proof of what caused late delivery.

## Summary

Use the built-in Analyst for exploratory questions and verify the numbers yourself. Session 1 uses a different production dataset to show why recurring reports benefit from agreed definitions, missing-data rules and a custom agent with a consistent output format.

## Note: If Analyst isn't available

Use standard Copilot Chat with the same workbook and prompts if it supports attachments and data analysis. If it cannot compute or plot the data, use an Excel PivotTable for supplier and monthly averages, the formulas above, and Excel charts. If neither agent experience is available, compare your Excel results and the reference table with the instructor.
