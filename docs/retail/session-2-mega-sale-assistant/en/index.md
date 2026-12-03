---
layout: default
title: Session 2 - Mega Sale Assistant (English)
lang: en
---

# Session 2 - Mega Sale Assistant (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

You're working at **Tailwind Traders**, a simulated health and beauty retailer.

> Tailwind Traders is a fictitious company. Read the [company introduction](../../index.md).

In Session 1, Mega Sale Assistant answered document questions.  
In this lab, you move the use case into **Copilot Studio** and add a structured **Report a store issue** flow.

The agent still answers sale policy questions, but now it can collect issue reports in a fixed format, mark urgent pricing issues, and send confirmation email.

- **Tool:** Microsoft Copilot Studio (standard harness)
- **Estimated time:** 60-75 minutes
- **Level:** Beginner, no code (copy/paste formulas)

You'll learn how to:

- Build a topic for consistent issue intake
- Use variables and conditions for urgency logic
- Generate report ID automatically
- Send structured confirmation with Outlook connector

---

## Before you start

Check each item before the lab. Select a file name to download it, and save files somewhere easy to find.

> All files are **fictional** and created for training only.

| Done | What you need | Details |
|---|---|---|
| [ ] | Access to **Copilot Studio** | Open [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) |
| [ ] | A buildable **environment** | Use your training/developer environment |
| [ ] | Outlook mailbox (Task 4) | Needed for Office 365 Outlook connector |
| [ ] | File 1 (PDF): [`Mega-Sale-Playbook.pdf`](Mega-Sale-Playbook.pdf) | Sale dates and policy rules |
| [ ] | File 2 (Word): [`Store-Execution-Guide.docx`](Store-Execution-Guide.docx) | Store operations guidance |
| [ ] | File 3 (Word): [`Mega-Sale-FAQ.docx`](Mega-Sale-FAQ.docx) | Frequently asked sale questions |

---

## Scenario

Store Operations receives many store issues during Mega Sale week.  
Problems arrive through calls and chat in different formats, often missing key details.

This causes two problems:

1. Teams spend time asking follow-up questions
2. Urgent pricing issues are mixed with normal requests

Tailwind Traders needs one assistant that both answers policy questions and captures issue reports in a consistent, triaged flow.

---

## Task 1 - Create Mega Sale Assistant

### Task 1.1 - Create the agent

1. Open [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com).
2. Confirm the correct environment.
3. Select **Agent** (or **Agents**) > **New agent** > **Agent (Standard)**.
4. Use:

   - Name:

     ```text
     Mega Sale Assistant
     ```

   - Schema name:

     ```text
     lab_megasale
     ```

5. Select **Create**.

### Task 1.2 - Configure description and instructions

In **Overview** > **Details** > **Edit**, set:

- Description:

  ```text
  Answers Mega Sale questions and captures store issue reports in a standard flow.
  ```

- Instructions:

  ```text
  # Role
  You are Mega Sale Assistant.

  # What you do
  - Answer questions about sale dates, discount rules, exclusions, coupons,
    checkout, labels, stockout handling, and escalation.
  - Use only uploaded knowledge files and cite source context.
  - When users need to report a store incident, use the
    "Report a store issue" topic.

  # How you answer
  - Keep answers concise and practical.
  - Use numbered steps for operational procedures.

  # Boundaries
  - Do not guess when source information is missing.
  - Do not expose employee or customer personal data.
  ```

6. Select **Save**.

### Task 1.3 - Add knowledge and quick test

1. Open **Knowledge**.
2. Upload:
   - `Mega-Sale-Playbook.pdf`
   - `Store-Execution-Guide.docx`
   - `Mega-Sale-FAQ.docx`
3. In test panel, send:

   ```text
   Which items are excluded from the sale discount?
   ```

**Expected result:** Mentions excluded items with source-grounded answer.

---

## Task 2 - Build topic: Report a store issue

### Task 2.1 - Create topic details

1. Open **Topics** > **Add a topic** > **From blank**.
2. Set:

- Name:

  ```text
  Report a store issue
  ```

- Description:

  ```text
  Collects store issue details, assigns priority, and sends confirmation.
  ```

- Model description:

  ```text
  Use this topic when staff want to report issues such as stockout,
  label error, discount not applying, or customer complaint.
  ```

3. Add **Send a message**:

   ```text
   I can help you report a store issue. I need 4 quick details.
   ```

### Task 2.2 - Add 4 question nodes

1. Question 1:

   - Text:

     ```text
     What is your store code? (for example, S012)
     ```

   - Identify: **User's entire response**
   - Variable:

     ```text
     StoreCode
     ```

2. Question 2:

   - Text:

     ```text
     What type of issue is it?
     ```

   - Identify: **Multiple choice options**
   - Options:

     ```text
     Out of stock
     ```

     ```text
     Price label error
     ```

     ```text
     Discount not applied at checkout
     ```

     ```text
     Customer complaint
     ```

     ```text
     Other
     ```

   - Variable:

     ```text
     IssueType
     ```

3. Question 3:

   - Text:

     ```text
     Which product is affected? Enter product name, or type N/A.
     ```

   - Identify: **User's entire response**
   - Variable:

     ```text
     ProductName
     ```

4. Question 4:

   - Text:

     ```text
     Please describe the issue in one or two sentences.
     ```

   - Identify: **User's entire response**
   - Variable:

     ```text
     IssueDetails
     ```

> If a Condition node is auto-created under the multiple-choice question, delete it and add your own in Task 3.

---

## Task 3 - Add triage logic and summary

### Task 3.1 - Create report number

Add **Set a variable value**:

- Variable: `ReportID`
- Formula:

  ```text
  "MS-" & Text(Now(), "mmdd-hhmmss")
  ```

### Task 3.2 - Determine priority

1. Initialize variable:

   - Variable: `Priority`
   - Value:

     ```text
     ""
     ```

2. Add condition:

- If `IssueType = Price label error` OR `Discount not applied at checkout`:
  - Set `Priority`:

    ```text
    Urgent
    ```

  - Send message:

    ```text
    This issue is URGENT because it affects the price customers pay.
    ```

- All other conditions:
  - Set `Priority`:

    ```text
    Standard
    ```

### Task 3.3 - Show report summary

Add **Send a message**:

```text
Your report has been logged.

Report ID: {Topic.ReportID}
Priority: {Topic.Priority}
Store: {Topic.StoreCode}
Issue type: {Topic.IssueType}
Product: {Topic.ProductName}
Details: {Topic.IssueDetails}
```

---

## Task 4 - Send confirmation email

### Task 4.1 - Add Outlook tool

1. Open **Tools** > **Add a tool**.
2. Add connector: **Office 365 Outlook** > **Send an email (V2)**.
3. Create connection if needed.
4. Set usage to **Only when referenced by topics or agents**.
5. Save.

### Task 4.2 - Build global email variables

In topic flow, add:

1. `Global.EmailSubject`:

   ```text
   "[Store Issue] " & Topic.ReportID & " - " & Topic.Priority & " - Store " & Topic.StoreCode
   ```

2. `Global.EmailBody`:

   ```text
   "<p>A new store issue has been reported.</p>" &
   "<p><b>Report ID:</b> " & Topic.ReportID & "<br>" &
   "<b>Priority:</b> " & Topic.Priority & "<br>" &
   "<b>Store:</b> " & Topic.StoreCode & "<br>" &
   "<b>Issue type:</b> " & Text(Topic.IssueType) & "<br>" &
   "<b>Product:</b> " & Topic.ProductName & "<br>" &
   "<b>Details:</b> " & Topic.IssueDetails & "<br>" &
   "<b>Reported by:</b> " & System.User.DisplayName & "</p>"
   ```

### Task 4.3 - Call Send an email (V2)

Set inputs:

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

Then send confirmation:

```text
A confirmation email has been sent. Keep your Report ID for follow-up.
```

---

## Task 5 - End-to-end test

1. Ask a knowledge question:

   ```text
   When is the store display deadline?
   ```

2. Start incident intake:

   ```text
   I need to report a store issue
   ```

3. Test an urgent path:
   - Store code: `S012`
   - Issue type: `Discount not applied at checkout`
   - Product: `HydraGlow Hydrating Toner 200ml`
   - Details: `The discount is not applied at checkout.`

4. Test a standard path:
   - Issue type: `Out of stock`

Check that:

- Priority becomes **Urgent** for pricing impact
- Priority stays **Standard** for non-pricing issues
- Report ID is generated
- Email is sent with complete details

---

## Summary

You built Mega Sale Assistant in Copilot Studio with a structured incident flow:

- Knowledge-grounded policy Q&A
- Standardized issue intake topic
- Priority triage logic
- Email confirmation handoff

### Key idea

Copilot Studio topics are best when your team needs stable process steps, mandatory fields, and predictable routing outcomes.

---

## Note: If Outlook connector isn't available

If Office 365 Outlook is blocked by policy:

1. Skip Task 4.
2. Keep summary output in chat.
3. Add this closing message:

```text
Please copy this report and send it to the Mega Sale project mailbox.
```

