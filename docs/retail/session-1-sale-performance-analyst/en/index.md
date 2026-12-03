---
layout: default
title: Session 1 - Sale Performance Analyst (English)
lang: en
---

# Session 1 - Sale Performance Analyst (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

You're working at **Tailwind Traders**, a simulated health and beauty retailer.

> Tailwind Traders is a fictitious company. Read the [company introduction](../../index.md).

In this lab, you analyze the same sales file in three rounds:

1. **Round 1:** Use **Analyst** (built-in agent in Microsoft 365 Copilot)
2. **Round 2:** Build your own **Sale Performance Analyst** agent with Tailwind Traders business rules
3. **Round 3:** Add a **skill** so your agent can create a daily flash report in a fixed layout

At the end, you compare all three rounds and decide which approach fits which job.

- **Tools:** Analyst and Agent Builder in Microsoft 365 Copilot
- **Estimated time:** 60-75 minutes
- **Level:** Beginner to intermediate, no code

You'll learn how to:

- Use Analyst to analyze an Excel file
- Build an agent that always applies your business rules
- Add a skill for repeatable output format
- Compare speed, consistency, and setup effort across approaches

---

## Before you start

Check each item before the lab. Select a file name to download it, and save files somewhere easy to find (for example, your desktop).

> All files are **fictional** and created for training only.

| Done | What you need | Details |
|---|---|---|
| [ ] | A work account with access to **Microsoft 365 Copilot Chat** | Open [https://m365.cloud.microsoft](https://m365.cloud.microsoft) and confirm you can open **Copilot** |
| [ ] | Access to **Analyst** in Microsoft 365 Copilot | In Copilot, check **Agents** for **Analyst**. Analyst requires a Microsoft 365 Copilot license and may have monthly usage limits. |
| [ ] | Access to **Agent Builder** in Microsoft 365 Copilot | In Copilot, confirm you can open **Agents & Skills** > **New agent** |
| [ ] | File 1 (Excel): [`Mega-Sale-Sales-Data.xlsx`](Mega-Sale-Sales-Data.xlsx) | Sales data for all rounds. Columns: Date, Store Code, Region, Category, Product, Units Sold, Sales Amount, Stock Remaining |
| [ ] | File 2 (Skill package, .zip): [`daily-flash-report-skill.zip`](daily-flash-report-skill.zip) | Ready-made skill package for Task 5. **Don't unzip it.** |

---

## Scenario

Every morning during Mega Sale season, a sales analyst at Tailwind Traders spends about **one hour** preparing a summary for management from one Excel file.

The pressure increases during **Mega Sale Week (1-7 December)**, when teams ask questions like:

- "Which day and category performed best?"
- "Which products are close to stockout?"
- "Can we get a flash report in the same format every day?"

Microsoft 365 Copilot already includes **Analyst**. But Tailwind Traders also wants a custom agent that knows company rules.

**Your task:**

1. Run the same 3 questions with built-in **Analyst**
2. Build your own **Sale Performance Analyst**
3. Add a **daily flash report skill**
4. Compare all results and decide which tool to use for each scenario

---

## Task 1 - Understand the data and test questions

Before asking any AI tool, understand the data and the business rules.

### Task 1.1 - Review the file

1. Open `Mega-Sale-Sales-Data.xlsx` in Excel.
2. Review these columns:

   | Column | Meaning |
   |---|---|
   | **Date** | Sale day (1-7 December) |
   | **Store Code** | Store identifier (for example S03) |
   | **Region** | Store region |
   | **Category** | Product category (for example Skincare) |
   | **Product** | Product name |
   | **Units Sold** | Units sold on that day |
   | **Sales Amount** | Sales amount after discount |
   | **Stock Remaining** | Units left at end of day |

3. Confirm what's **not** in the data: no cost or margin fields.

### Task 1.2 - Record business rules

Use these rules in Round 2 and Round 3:

- **Low stock** means **fewer than 20 units**
- For stock questions, use the **most recent date** in the data
- For management summaries, lead with the **conclusion first**

### Task 1.3 - Prepare the 3 test questions

You will use exactly the same 3 questions in all rounds:

**Q1**

```text
Which day and which category performed best during the sale?
```

**Q2**

```text
Which products are at risk of running out of stock?
```

**Q3**

```text
Summarize Mega Sale performance for the management team.
```

### Task 1.4 - Prepare a comparison table

Copy this table to a note or document and fill it as you proceed:

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| Numbers are correct | | | |
| Q2 uses low-stock rule (<20) | | | |
| Q3 starts with conclusion | | | |
| Response speed | | | |
| Setup effort | | | |
| Output consistency | | | |

---

## Task 2 - Round 1: Use built-in Analyst

### Task 2.1 - Open Analyst and upload the file

1. Open [https://m365.cloud.microsoft](https://m365.cloud.microsoft) and go to **Copilot**.
2. Under **Agents**, open **Analyst**.
3. Attach `Mega-Sale-Sales-Data.xlsx` in the chat.

### Task 2.2 - Ask the 3 questions

1. Send Q1:

   ```text
   Which day and which category performed best during the sale?
   ```

2. Send Q2:

   ```text
   Which products are at risk of running out of stock?
   ```

3. Send Q3:

   ```text
   Summarize Mega Sale performance for the management team.
   ```

4. Fill the **Round 1** column in your comparison table.

**What to notice:**

- Analyst is thorough, but usually slower
- Q2 may not use Tailwind Traders' low-stock rule unless you explicitly provide it
- Q3 layout may vary between chats
- Next time, another user must upload the file and explain rules again

---

## Task 3 - Round 2: Build your Sale Performance Analyst

In this round, use the same creation flow as Session 1 Ask HR:

1. Describe the agent in **Message Agent Builder**
2. Review and refine in **Configure**

### Task 3.1 - Open Agent Builder

1. In Copilot, select **Agents & Skills** > **New agent**.

### Task 3.2 - Describe the agent

1. Copy and send this in **Message Agent Builder**:

   ```text
   Create an agent called "Sale Performance Analyst".
   It analyzes Mega Sale Week sales data from my Excel file.
   It must use code for all calculations and charts.
   It should answer with one-sentence conclusion first, then key numbers,
   and then up to 3 "What this means" bullet points.
   It must apply these rules:
   - Low stock means fewer than 20 units.
   - Stock checks must use the most recent date in the data.
   - If the data does not contain cost or margin, it must say "Not in the data".
   Tone should be clear and practical for business users.
   ```

### Task 3.3 - Refine the generated instructions

1. In **Configure**, open **Instructions**.
2. Replace the generated content with:

   ```text
   # Role
   You are Sale Performance Analyst.

   # What you do
   - Analyze Mega Sale sales data from the workbook.
   - Use code for every numeric answer. Do not estimate.
   - Create charts when helpful.

   # Business rules
   - Mega Sale Week is 1-7 December.
   - "Low stock" means fewer than 20 units remaining.
   - For stock questions, use the most recent date in the workbook.
   - Sales Amount is after discounts.
   - Cost and margin are not in this data.

   # How you answer
   - Start with one-sentence conclusion.
   - Then provide a compact table of key numbers.
   - Then add up to 3 bullet points: "What this means".
   - State assumptions when needed.
   - Use whole numbers for money and units.

   # Boundaries
   - Do not invent missing data.
   - If a question needs cost or margin, answer "Not in the data".
   ```

### Task 3.4 - Add knowledge and starter prompts

1. In **Knowledge**, upload `Mega-Sale-Sales-Data.xlsx`.
2. In **Starter prompts**, add:

- **Starter prompt 1**
  - Title:

    ```text
    Best day and category
    ```

  - Message:

    ```text
    Which day and which category performed best during the sale?
    ```

- **Starter prompt 2**
  - Title:

    ```text
    Low stock check
    ```

  - Message:

    ```text
    Which products are at risk of running out of stock?
    ```

- **Starter prompt 3**
  - Title:

    ```text
    Management summary
    ```

  - Message:

    ```text
    Summarize Mega Sale performance for the management team.
    ```

3. Select **Create**.

---

## Task 4 - Round 2: Test your agent

### Task 4.1 - Ask the same 3 questions

1. Send Q1.
   - **Expected result:** Best day is **1 December**; top category is **Skincare**.
2. Send Q2.
   - **Expected result:** Uses low-stock rule **< 20 units**.
3. Send Q3.
   - **Expected result:** Conclusion first, then key numbers, then "What this means".
4. Fill the **Round 2** column in your comparison table.

### Task 4.2 - Verify one number manually

1. In Excel, filter `Date = 1 December` and check total `Sales Amount`.
2. Ask the agent:

   ```text
   What were total sales on 1 December?
   ```

3. Compare with Excel. If needed, ask:

   ```text
   Show me the code you used.
   ```

---

## Task 5 - Round 3: Add daily flash report skill

Management wants a flash report in the same structure every day. This is a good fit for a skill.

### Task 5.1 - Upload the skill package

1. Open **Agents & Skills**.
2. On **Sale Performance Analyst**, open **...** > **Edit**.
3. In **Skills**, select **Add**.
4. Upload `daily-flash-report-skill.zip` (don't unzip).
5. Review the skill `name`, `description`, and included template.
6. Select **Update**.

### Task 5.2 - Test the skill

Send each request and compare with expected behavior:

**Test-1**

```text
Create the flash report for 2 December.
```

**Expected result:** Uses report template structure and includes category chart.

**Test-2**

```text
Create the flash report for 5 December.
```

**Expected result:** Same layout as Test-1; low-stock logic still uses `< 20`.

**Test-3**

```text
Create the latest flash report.
```

**Expected result:** Uses most recent date in data and states which date it used.

**Test-4**

```text
Which day and which category performed best during the sale?
```

**Expected result:** Normal analytical answer (Q1), not flash report format.

Then send Q3 again and fill the **Round 3** column in your comparison table.

---

## Task 6 - Compare and decide

Review your table and decide:

- When should your team use built-in **Analyst**?
- When should your team use your custom **Sale Performance Analyst**?
- When should your team use **agent + skill**?

Typical conclusion:

- **Analyst:** Best for one-off deep analysis of new files
- **Custom agent:** Best for recurring questions on the same data with fixed business rules
- **Agent + skill:** Best for repeatable output format (for example, daily flash report)

---

## Summary

You completed three rounds with the same data and same questions:

- Used built-in **Analyst**
- Built **Sale Performance Analyst** with business rules
- Added a **daily flash report skill**
- Compared correctness, consistency, speed, and setup effort

### Key idea

Analyst is powerful for general analysis. Custom agents and skills are better when your organization needs shared rules and consistent output.

---

## Note: If Analyst isn't available

If your tenant doesn't have Analyst access, continue the lab using this reference behavior for Round 1:

- Q1 usually identifies **1 December** and **Skincare**
- Q2 may use a generic definition of risk (not always `< 20`)
- Q3 is usually detailed but layout can vary

Fill Round 1 from this reference, then continue Round 2 and Round 3 normally.

## Note: If Skills aren't available

If **Skills** is not available in your environment, add the daily flash report procedure to **Instructions** instead:

```text
When asked for a daily flash report:
1. Confirm report date. If missing, use the latest date in the data.
2. Use code for all numbers.
3. Compare with previous day when applicable.
4. Output in fixed sections: Headline, Key numbers, Top 5 products,
   Low-stock alert (<20), and Actions for today.
5. If data is missing, say "Not in the data".
```

