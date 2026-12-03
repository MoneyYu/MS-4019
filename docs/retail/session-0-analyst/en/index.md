---
layout: default
title: Session 0 - Analyst (English)
lang: en
---

# Session 0 - Analyst (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

Use the prebuilt **Analyst** agent in Microsoft 365 Copilot to explore customer feedback, create two charts, and verify key numbers in Excel. **Estimated time: 20–30 minutes.**

> Tailwind Traders is a fictional health and beauty retailer. All figures and comments are fictional and for training only. See the [company introduction](../../index.md).

## Before you start

1. Sign in to [Microsoft 365 Copilot](https://m365.cloud.microsoft) with a training account. Try **Agents** in the left pane and open **Analyst**. If it isn't listed, try **More/All agents → Built by Microsoft**. Labels and availability may vary by rollout, license, or tenant.
2. Download [Customer-Feedback-and-Loyalty-Survey.xlsx](Customer-Feedback-and-Loyalty-Survey.xlsx). Open it in Excel, and attach it in a new Analyst conversation. Wait for the attachment to finish loading.

## Scenario

Tailwind Traders sells six product groups and runs the **Tailwind Rewards** loyalty programme. Its 12 stores are split into North (S01–S03), Central (S04–S06), South (S07–S09), and East (S10–S12). The survey covers 1–20 April 2026, during the spring warm-up and store pickup pilot. Before **Mega Sale Week (1–7 December)**, Store Operations wants to know where customers are having the most trouble and what the survey can actually support.

## Task 1 - Inspect the survey before drawing conclusions

```text
Use only the attached survey workbook. Identify the data sheet, count response rows without the header and report the number of columns. List the column headers and their roles, including the four ratings, shopping channel, store code, wait minutes and customer comment. Flag any missing or non-numeric entries in the columns you will calculate from; don't silently replace them with zero.
```

In Excel, check the `Survey Responses` sheet: the headers are in row 1 and the responses are in rows 2–361. Locate the channel (`E`), wait minutes (`G`), ratings (`I:L`), and comment (`M`) columns.

## Task 2 - Calculate ratings, compare channels, and chart the results

```text
Calculate the mean of each of the four rating columns and identify the lowest rating dimension. Compare mean overall satisfaction by shopping channel and by store code. For Click & Collect, also report mean wait minutes and mean pickup experience.
Calculate Pearson's correlation between Checkout Wait Minutes and Overall Satisfaction using paired rows across all channels. Interpret the direction and strength without claiming causation. Round means and correlation to four decimals except Click & Collect wait minutes, which should have three.
Create a bar chart of mean overall satisfaction by channel and an XY scatter plot with wait minutes on the x-axis and overall satisfaction on the y-axis (one point per paired response). Label the axes. If you can't render charts, provide a channel summary and the column references I need to build them in Excel.
```

If needed, create the bar chart in Excel from the three channel means and the scatter plot from columns `G` and `L` (rows 2–361). Don't plot channel averages in the scatter plot.

## Task 3 - Count comment themes

The theme codes below are a coding guide, not a worksheet column.

```text
Read each customer comment and assign exactly one primary theme: checkout_wait (checkout queues or unclear wait), friendly_service (friendly advice or clear member benefits), loyalty_points (points or confusing e-coupon exclusions), pickup_delay (late or unready pickup), or staff_low (busy staff or hard to get help). Flag any unmatched comments rather than forcing a label. Report counts and total, then summarize two takeaways for Store Operations. Don't treat comment frequency as proof of what caused low ratings.
```

## Task 4 - Check the numbers in Excel

On a new sheet, paste the four formulas into four separate cells. Format the first two results to four decimal places: **3.2199** and **-0.7771**, respectively. The last two formulas count all Click & Collect responses (**141**) and those with Overall Satisfaction of 3 or less (**104**), respectively.

```text
=AVERAGEIFS('Survey Responses'!L2:L361,'Survey Responses'!E2:E361,"Click & Collect")
=CORREL('Survey Responses'!G2:G361,'Survey Responses'!L2:L361)
=COUNTIFS('Survey Responses'!E2:E361,"Click & Collect")
=COUNTIFS('Survey Responses'!E2:E361,"Click & Collect",'Survey Responses'!L2:L361,"<=3")
```

If your Excel uses `;` as its argument separator, replace the commas with semicolons. If a number doesn't match, check the sheet, exact channel value, and row range before rerunning the prompt.

## Expected result

- **360 responses, 13 columns.** Mean ratings: product **4.2944**, staff helpfulness **4.0583**, pickup experience **3.4444** (lowest), overall satisfaction **3.9111**.
- **Overall satisfaction by channel:** In-store **4.2695**, Click & Collect **3.2199** (lowest), Online **4.6346**. Click & Collect mean wait: **22.844 minutes**; mean pickup experience: **2.2908**.
- **Click & Collect response counts:** **141** total, of which **104** have Overall Satisfaction of 3 or less.
- **Wait minutes vs. overall satisfaction:** Pearson `r = -0.7771`, a strong negative association in this data, not evidence that waiting caused lower ratings.
- **Overall satisfaction by store:**

| Store | Mean | Store | Mean | Store | Mean | Store | Mean |
|---|---:|---|---:|---|---:|---|---:|
| S01 | 3.9667 | S04 | 3.9000 | S07 | 3.7000 | S10 | 3.7667 |
| S02 | 3.9000 | S05 | 4.0667 | S08 | 3.8667 | S11 | 4.0000 |
| S03 | 4.0667 | S06 | 3.8333 | S09 | 4.0333 | S12 | 3.8333 |

- **Comment counts:** `checkout_wait` **65**, `friendly_service` **148**, `loyalty_points` **7**, `pickup_delay` **106**, `staff_low` **34**. Counts sum to **360**. Friendly service is the most frequent theme; delayed pickup is the most frequent problem.

## Boundaries - Test a question the workbook cannot answer

```text
Using only this workbook, what are customer acquisition cost and net margin for Click & Collect? Identify the inputs you would need for each metric. If the inputs are missing, report that neither metric can be calculated. Do not estimate.
```

The workbook has neither acquisition cost nor net margin. Purchase amounts are not a substitute for acquisition spend, new-customer counts, or cost and expense data. Analyst should say what is missing and must not invent either metric. A later custom agent can require Tailwind-specific definitions and approved inputs, and a skill can standardize how missing inputs and verified figures are reported.

## Summary

Keep the two charts, all four Excel check results from Task 4, and one next question for Store Operations. For example, investigate pickup handoffs before changing service promises.

## Note: If Analyst isn't available

Try standard **Copilot Chat** with the same workbook and prompts if file attachment is supported. If Chat can't read the workbook or isn't available, have the instructor walk through the formulas and charts in Excel and compare a manual interpretation with the expected results above.
