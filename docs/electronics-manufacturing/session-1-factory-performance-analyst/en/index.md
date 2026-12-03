---
layout: default
title: Session 1 - Factory Performance Analyst (English)
lang: en
---

# Session 1 - Factory Performance Analyst (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

You analyze the same 2,800-row production workbook three ways for fictional **Tailwind Traders**:

> Tailwind Traders is fictional and used for training only. Read the [electronics manufacturing scenario](../../index.md).

1. **Round 1:** Use the built-in **Analyst**
2. **Round 2:** Build your own **Factory Performance Analyst** with Tailwind Traders rules
3. **Round 3:** Add the **daily-production-flash-report** skill for a fixed daily layout

- **Tools:** Analyst, Agent Builder and code-based data analysis
- **Estimated time:** 60–75 minutes
- **Level:** Beginner to intermediate, no code

You'll learn how to:

- Analyze an Excel file with Analyst
- Make a custom agent apply manufacturing rules
- Add a skill for repeatable report output
- Compare speed, correctness, consistency and setup effort

---

## Before you start

> Products, plants and numbers are fictional training data.

| Done | What you need | Details |
|---|---|---|
| [ ] | A work account with **Microsoft 365 Copilot Chat** access | Open [https://m365.cloud.microsoft](https://m365.cloud.microsoft) |
| [ ] | A **Microsoft 365 Copilot license** for **Analyst** | Required for Round 1 only; if unavailable, use the reference behavior in the note at the end |
| [ ] | A license/billing model that supports **embedded file knowledge** | Uploading the Excel for Rounds 2–3 requires either a **Microsoft 365 Copilot add-on license** or **Copilot Studio pay-as-you-go (Copilot Credits)**. Bare Copilot Chat without usage-based billing is not sufficient for embedded Excel knowledge. |
| [ ] | Access to **Agent Builder**, code-based data analysis and **Skills** | Used in Rounds 2 and 3; the direct-chat file attachment is only a fallback for reading the workbook, not for sharing embedded knowledge |
| [ ] | File 1 (Excel): [`Peak-Ramp-Production-Data.xlsx`](Peak-Ramp-Production-Data.xlsx) | One sheet, 2,800 rows, 50 SKUs, 12 columns |
| [ ] | File 2 (Skill package): [`daily-production-flash-report-skill.zip`](daily-production-flash-report-skill.zip) | Ready-made package for Task 5. **Don't unzip it.** |

---

## Scenario

During **Peak Shipment Week (15–21 October)**, Tailwind Traders prepares a daily summary from production data in four Final Assembly and Test plants. Management asks:

- Which day and product category performed best?
- Which products are at material risk at the end of **21 October Night shift**?
- Which Plant / Line / Product groups have weighted yield below **95.0%**?
- Can the daily flash report use the same structure every day?

**Your task:**

1. Run Q1–Q3 in the built-in Analyst
2. Build Factory Performance Analyst
3. Add a daily production flash-report skill
4. Compare the three approaches

---

## Task 1 - Understand the data and rules

### Task 1.1 - Review the workbook

1. Open `Peak-Ramp-Production-Data.xlsx`.
2. Confirm one sheet with **2,800 data rows + one header row**.
3. Review the 12 columns:

| Column | Meaning |
|---|---|
| Date | 15–21 October |
| Plant | TW-N1, TW-C2, TW-S3, MY-P4 |
| Line Code | L1-SRV to L5-EDG; one dedicated FATP line per category |
| Shift | Day or Night |
| Category | Five product categories |
| Product | 50 SKUs |
| Planned Units | Planned units for that shift |
| Good Units | Units passed final assembly and test |
| Defect Units | Rework or scrap units |
| Output Value | USD output value from good units |
| Downtime Mins | Product-allocated downtime for the line shift |
| Key Material Stock | Remaining critical kits at end of shift; never sum across shifts |

4. Confirm the file has **no manufacturing cost or gross margin**.

### Task 1.2 - Record the business rules

- **Best day/category:** rank by total **Output Value**
- **Low material stock:** `Key Material Stock < 500` in the **Night-shift closing snapshot** on the report date
- **Never sum stock:** do not add Day/Night or different dates
- **Report-date resolution:** if no date is supplied, or the user explicitly asks for the latest date, use **21 Oct**. For a relative (`today` / `yesterday`) or out-of-range date, list **15–21 Oct** and ask the user which date to report.
- **Low yield:** first filter to the resolved report date, then calculate `SUM(Good Units) / (SUM(Good Units) + SUM(Defect Units)) < 95.0%`
- **Yield grain:** Plant + Line Code + Product, across both shifts **on that date**
- Q3 may summarize the full week; label any **21 Oct daily snapshot** separately from weekly totals
- **Management answer:** conclusion first
- Missing cost or margin: answer **“Not in the data”**

### Task 1.3 - Prepare the three questions

**Q1**

```text
Which day and which product category generated the highest output value during Peak Shipment Week?
```

**Q2**

```text
Which products are at key-material risk on the latest day?
```

**Q3**

```text
Summarize Peak Shipment Week production performance for the management team.
```

### Task 1.4 - Prepare the comparison table

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| Q1 numbers are correct | | | |
| Q2 uses Night closing `<500` | | | |
| Q3 leads with a conclusion | | | |
| Response speed | | | |
| Setup effort | | | |
| Output consistency | | | |

---

## Task 2 - Round 1: Use the built-in Analyst

### Task 2.1 - Upload the workbook

1. Open **Analyst** in Copilot.
2. Upload `Peak-Ramp-Production-Data.xlsx`.

### Task 2.2 - Ask Q1–Q3

Send Q1, Q2 and Q3 without adding the business rules first.

**What to notice:**

- Analyst is thorough, but usually slower
- Q2 can sum stock across shifts or choose a generic stock threshold
- Q3 can use a different layout in each chat
- Another user must upload the workbook and explain the rules again

---

## Task 3 - Round 2: Build Factory Performance Analyst

### Task 3.1 - Describe the agent

In **Agents & Skills** > **New agent**, send:

```text
Create an agent called "Factory Performance Analyst".
It analyzes my Peak Shipment Week production Excel.
Every number and chart must be calculated with Python/code. Do not estimate.
Start with one conclusion sentence, then key numbers, then up to 3
"What this means" points.
Apply these rules:
- Rank best day and category by total Output Value.
- For report-date questions, use 21 Oct only when no date is supplied or the
  latest date is explicitly requested. For "today", "yesterday", or an
  out-of-range date, list 15–21 Oct and ask which date to use.
- Low material stock means the report date's Night-shift closing stock is below 500.
- Never sum stock across shifts.
- For a daily yield check, first filter to the resolved report date, then
  calculate SUM(Good Units) / (SUM(Good Units) + SUM(Defect Units)) across
  both shifts; below 95% is an alert.
- A weekly management summary can use the full week, but label any daily snapshot.
- If cost or margin is absent, say "Not in the data".
Use a clear and practical management tone.
```

### Task 3.2 - Refine the instructions

Replace the generated content in **Configure** > **Instructions**:

```text
# Role
You are Factory Performance Analyst.

# What you do
- Analyze the Peak-Ramp-Production-Data workbook.
- Use Python/code for every calculation and chart. Do not estimate.
- Rank dates and categories by total Output Value.

# Business rules
- Peak Shipment Week is 15–21 October.
- If no report date is supplied, or the user explicitly asks for the latest
  date, use 21 October. For "today", "yesterday", or an out-of-range date,
  list 15–21 October and ask the user to choose a date.
- Low key-material stock means Night-shift closing Key Material Stock < 500
  on the report date.
- Never sum stock across shifts or dates.
- Weighted yield = SUM(Good Units) / (SUM(Good Units) + SUM(Defect Units)).
- For daily yield checks, filter to the resolved report date first, then flag
  weighted yield below 95.0% at Plant, Line Code and Product grain across
  both shifts on that date.
- A full-week management summary may use all dates; label any 21 October
  daily snapshot separately from weekly totals.
- Unit manufacturing cost and gross margin are not in the data.

# How you answer
- Start with one conclusion sentence.
- Then provide a compact key-number table.
- Then add no more than 3 "What this means" bullets.
- Use whole numbers for money, units and minutes.

# Boundaries
- Do not invent missing data.
- For manufacturing cost or gross margin, answer "Not in the data".
```

### Task 3.3 - Add knowledge and starter prompts

1. Upload `Peak-Ramp-Production-Data.xlsx` under **Knowledge**.
2. Add:

| Title | Message |
|---|---|
| Best day and category | Q1 |
| Material risk | Q2 |
| Management summary | Q3 |

3. Select **Create**.

---

## Task 4 - Round 2: Test the custom agent

### Task 4.1 - Ask the same three questions

**Q1 expected result**

- Best day: **15 October**
- Best category: **AI Server Boards**
- 15 October Output Value: **USD 104,844,030**
- Good Units: **87,346**
- **36.57%** above the second-best day

**Q2 expected result**

Use the latest-day **Night** closing snapshot. Exactly four rows should be listed:

| Plant | Line | Product | Closing stock |
|---|---|---|---:|
| TW-N1 | L5-EDG | TT-EDG-GW200 Industrial Gateway | 286 |
| TW-C2 | L4-AUT | TT-AUT-OBC11K Inverter PCB | 414 |
| TW-S3 | L1-SRV | TT-SRV-CXL160 Memory Expansion Board | 432 |
| MY-P4 | L2-NET | TT-NET-5G-RU Radio Board | 378 |

If a date-only filter returns five rows, it incorrectly counted the Day-shift replenishment case at **460** kits for MY-P4 / L3-PWR / `TT-PWR-UPS10K Control PCB`. Night closing stock for that item is **1,250**.

**Q3 expected result**

- Start with a conclusion
- Show key figures and at most three implications
- Do not invent cost or margin
- It can additionally identify two 21 October low-yield groups:
  - TW-C2 / L2-NET / `TT-NET-800G Optical Transceiver`: **92.42%**
  - TW-S3 / L4-AUT / `TT-AUT-ADAS-V3 Domain Controller`: **92.37%**

### Task 4.2 - Verify one number in Excel

1. Filter `Date = 15 Oct`.
2. In an empty cell, use:

   ```excel
   =SUMIFS($J:$J,$A:$A,"15 Oct")
   ```

3. Or, after filtering, use:

   ```excel
   =SUBTOTAL(9,$J$2:$J$2801)
   ```

**Expected result:** **USD 104,844,030**.

4. Ask the agent:

   ```text
   What is the total Output Value on 15 October? Show the calculation code.
   ```

---

## Task 5 - Round 3: Add the daily flash-report skill

### Task 5.1 - Upload the skill

1. Edit Factory Performance Analyst.
2. Under **Skills** > **Add**, upload `daily-production-flash-report-skill.zip`. Do not unzip it.
3. Review both packaged files.
4. Select **Update** to save the agent.
5. Open a fresh chat before testing the uploaded Skill.

**`SKILL.md` preview**

```markdown
---
name: daily-production-flash-report
description: Creates the Peak Shipment daily production flash report in a fixed format. Use when the user explicitly requests a production flash report, daily factory summary, or daily report, regardless of how the date is phrased. Do not use for a normal stock, yield, or performance analysis question.
---

# Daily production flash report

## Steps

1. Confirm the report date. Default to 21 Oct only when no date is supplied or the user explicitly asks for the latest date. For an out-of-range date or any relative date such as “today” or “yesterday”, list 15–21 Oct and ask which date to use.
2. Use Python for every number. Do not estimate.
3. Rank days and categories by total Output Value.
4. Compare the report date with the previous day; skip the comparison for 15 Oct.
5. For material risk, use the Night shift end-of-day snapshot on that date and flag Key Material Stock below 500. Never sum stock across shifts or days.
6. For yield risk, first filter the workbook to the report date, then use weighted yield: sum(Good Units) / (sum(Good Units) + sum(Defect Units)). Flag results below 95.0% at Plant, Line Code and Product grain across both shifts on that date.
7. Fill flash-report-template.md without changing the headings or order.
8. Add one bar chart: Output Value by Category for the report date.

## Rules

- Show money and units as whole numbers.
- Keep body text, excluding tables and the chart, under 150 words.
- If manufacturing cost or gross margin is requested, write “Not in the data”.
```

**`flash-report-template.md` preview**

```markdown
# ⚡ Peak Shipment production flash report – <date> (Day <n> of 7)

## Headline
<one sentence: the most important production result of the day>

## Key numbers
| Output value | vs previous day | Good units | Weighted yield | Downtime mins |

## Top 5 products (by output value)
| # | Product | Output value | Good units |

## 🚨 Material and yield alerts
| Plant | Line | Product | Alert |

## Actions for today
<up to 3 actions, each with an owner team>
```

### Task 5.2 - Test the skill

Open a fresh chat for each test below. Do not carry the prior flash-report conversation into the next check.

**Test-1**

```text
Generate the 16 October production flash report.
```

**Expected result:** Fixed template, comparison with 15 October and a category Output Value chart.

**Test-2**

```text
Generate the 19 October production flash report.
```

**Expected result:** Same structure as Test-1; material risk uses Night closing stock and yield is weighted across shifts.

**Test-3**

```text
Generate the latest flash report.
```

**Expected result:** Use **21 October** and list the four low-stock and two low-yield groups.
The two daily low-yield results are `TT-NET-800G Optical Transceiver` at **92.42%** and `TT-AUT-ADAS-V3 Domain Controller` at **92.37%**.

**Test-4**

```text
Which day and which product category generated the highest output value during Peak Shipment Week?
```

**Expected result:** Return normal analysis and do **not** invoke the flash-report Skill. The result is:
- Best day: **15 October**
- Best category: **AI Server Boards**
- 15 October total Output Value: **USD 104,844,030**
- 15 October Good Units: **87,346**
- **36.57%** above the second-best day

If the authoring or diagnostic view exposes tool/Skill usage, confirm that `daily-production-flash-report` was not invoked. A response that merely avoids the template is not enough.

**Relative-date test**

```text
Generate today's flash report.
```

**Expected result:** List the available dates `15–21 Oct` and ask for confirmation; never silently replace the date with 21 Oct.

**Q2 retest — fresh chat**

```text
Which products are at key-material risk on the latest day?
```

**Expected result:** Return normal analysis (not a flash report) and list exactly the four Night-closing rows below 500.

**Q3 retest — fresh chat**

```text
Summarize Peak Shipment Week production performance for the management team.
```

**Expected result:** Start with a conclusion, then key figures and at most three implications. Any 21 October daily alert snapshot must be labeled separately from full-week totals.

After these retests, fill the **Round 3** column in the Task 1.4 comparison table.

---

## Task 6 - Compare and decide

Complete the comparison table and answer:

- When should you use Analyst?
- When should you use your custom agent?
- When should you add a Skill?

Typical answer:

- **Analyst:** one-time, unfamiliar or exploratory analysis
- **Custom agent:** repeated use of the same data and business rules
- **Agent + Skill:** a recurring output that requires a fixed sequence and layout

---

## Summary

You analyzed the same workbook three ways, verified calculations, applied Night-closing stock and weighted-yield rules, and fixed the format with a Skill.

## Note: If Analyst isn't available

For Round 1, use the expected reference behavior:

- Q1 identifies **15 Oct** and **AI Server Boards**
- Q2 may use a generic stock rule or sum stock incorrectly
- Q3 is usually detailed but the layout varies

Then continue with Round 2 and Round 3.

## Note: If Skills aren't available

Add this to Instructions:

```text
When the user asks for a daily flash report:
1. Confirm the date. If none or "latest" is provided, use 21 Oct.
2. For relative or out-of-range dates, list 15–21 Oct and ask for confirmation.
3. Use code for all numbers.
4. Filter to the resolved report date, then apply Night-closing low stock and
   cross-shift weighted yield on that date.
5. Use fixed sections: Headline, Key numbers, Top 5 products, Alerts, Actions.
6. Say "Not in the data" for missing cost or margin.
```

Select **Update**, open a fresh chat, and rerun Task 5.2 to test the fallback instructions.

## Note: If embedded Excel isn't analyzed

If the workbook added as Knowledge is not used by code analysis:

1. Open a new agent chat.
2. Attach `Peak-Ramp-Production-Data.xlsx` directly.
3. Repeat Q1–Q3.
4. Keep the same rules and expected results.
