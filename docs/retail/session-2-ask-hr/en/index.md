---
layout: default
title: Session 2 - Ask HR (English)
lang: en
---

# Session 2 - Ask HR (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

You're working at **Tailwind Traders**, a simulated health and beauty retailer.

> Tailwind Traders is a fictitious company. Read the [company introduction](../../index.md).

In Session 1, Ask HR answered policy questions and drafted leave requests.  
In this lab, you move the same use case into **Copilot Studio** and add a guided **Leave pre-check** process.

The pre-check asks for role, leave type, and dates, applies leave rules, and shares a clear result before users submit in MyHR.

- **Tool:** Microsoft Copilot Studio (standard harness)
- **Estimated time:** 60-75 minutes
- **Level:** Beginner to intermediate, no code (copy/paste formulas)

You'll learn how to:

- Build a topic with fixed question flow
- Store answers in variables and calculate with dates
- Apply multi-rule logic with conditions
- Send pre-check output via Outlook connector

---

## Before you start

Check each item before the lab. Select a file name to download it, and save files somewhere easy to find.

> All files are **fictional** and created for training only.

| Done | What you need | Details |
|---|---|---|
| [ ] | Access to **Copilot Studio** | Open [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) and sign in |
| [ ] | A buildable **environment** | Use the environment selector at top-right |
| [ ] | Outlook mailbox (Task 4) | Use the same account for Office 365 Outlook connector |
| [ ] | File 1 (PDF): [`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | HR source guide used by the agent |

---

## Scenario

HR teams answer the same leave questions every day. During Mega Sale preparation, repeated leave checks increase and managers spend extra time returning incomplete requests.

Tailwind Traders wants Ask HR to do two things in one place:

1. Answer leave and benefits questions from policy content
2. Run a structured leave pre-check before submission

---

## Task 1 - Create Ask HR in Copilot Studio

### Task 1.1 - Create the agent

1. Open [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com).
2. Confirm the correct environment.
3. Select **Agent** (or **Agents**), then choose **New agent** > **Agent (Standard)**.
4. Use:

   - Name:

     ```text
     Ask HR
     ```

   - Schema name:

     ```text
     lab_askhr
     ```

5. Select **Create**.

### Task 1.2 - Configure description and instructions

In **Overview** > **Details** > **Edit**, set:

- Description:

  ```text
  Answers leave and benefits questions and runs a leave pre-check before submission.
  ```

- Instructions:

  ```text
  # Role
  You are Ask HR, the leave and benefits helper.

  # What you do
  - Answer questions about leave types, leave application steps, overtime and
    time off in lieu, leave restrictions, and benefits.
  - Use only the Employee Leave & Benefits Guide and mention the source section.
  - When users want to check leave dates or eligibility, use the
    "Leave pre-check" topic.

  # Boundaries
  - Do not access personal leave balance.
  - Do not discuss other employees' personal information.
  - Do not approve or submit leave requests. Users submit in MyHR.
  ```

6. Select **Save**.

### Task 1.3 - Add knowledge and quick test

1. Open **Knowledge**.
2. Upload `Employee-Leave-and-Benefits-Guide.pdf`.
3. In test panel, send:

   ```text
   How many days of marriage leave do I get?
   ```

**Expected result:** Returns **5 days** with source reference.

---

## Task 2 - Build topic: Leave pre-check

### Task 2.1 - Create topic details

1. Open **Topics** > **Add a topic** > **From blank**.
2. Set:

- Name:

  ```text
  Leave pre-check
  ```

- Description:

  ```text
  Checks an employee leave request against policy rules before MyHR submission.
  ```

- Model description:

  ```text
  Use this topic when users want to check leave dates, leave eligibility,
  or leave request readiness before submission.
  ```

3. Add **Send a message** node:

   ```text
   Let's run a leave pre-check before you submit in MyHR. I will ask 4 quick questions.
   ```

### Task 2.2 - Add 4 question nodes

1. Question 1:

   - Text:

     ```text
     What's your role?
     ```

   - Identify: **Multiple choice options**
   - Options:

     ```text
     Store staff
     ```

     ```text
     Head office
     ```

   - Variable:

     ```text
     Role
     ```

2. Question 2:

   - Text:

     ```text
     What type of leave?
     ```

   - Identify: **Multiple choice options**
   - Options:

     ```text
     Annual leave
     ```

     ```text
     Personal leave
     ```

     ```text
     Sick leave
     ```

     ```text
     Marriage leave
     ```

     ```text
     Bereavement leave
     ```

     ```text
     Other
     ```

   - Variable:

     ```text
     LeaveType
     ```

3. Question 3:

   - Text:

     ```text
     What's the first day of your leave?
     ```

   - Identify: **Date**
   - Variable:

     ```text
     StartDate
     ```

4. Question 4:

   - Text:

     ```text
     What's the last day of your leave?
     ```

   - Identify: **Date**
   - Variable:

     ```text
     EndDate
     ```

> If auto-created Condition nodes appear under multiple-choice questions, delete them. You will add your own logic in Task 3.

---

## Task 3 - Add calculations and rule checks

### Task 3.1 - Create calculation variables

Add **Set a variable value** nodes in order:

1. `RestrictionStart`:

   ```text
   Date(Year(Topic.StartDate), 11, 28)
   ```

2. `RestrictionEnd`:

   ```text
   Date(Year(Topic.StartDate), 12, 7)
   ```

3. `LeaveDays`:

   ```text
   DateDiff(Topic.StartDate, Topic.EndDate, TimeUnit.Days) + 1
   ```

4. `NoticeDays`:

   ```text
   DateDiff(Today(), Topic.StartDate, TimeUnit.Days)
   ```

5. `InRestriction`:

   ```text
   Topic.StartDate <= Topic.RestrictionEnd && Topic.EndDate >= Topic.RestrictionStart
   ```

### Task 3.2 - Validate date sequence

Add a condition:

- If `LeaveDays < 1`, send:

  ```text
  The last day is earlier than the first day. Please restart and check your dates.
  ```

- Then **End current topic**.

### Task 3.3 - Evaluate restriction result

1. Initialize:

   - Variable: `RestrictionResult`
   - Value:

     ```text
     ""
     ```

2. Add condition branches:

- Branch 1 (`LeaveType = Sick leave` OR `Bereavement leave`):

  ```text
  OK: Sick and bereavement leave are not limited by the Mega Sale restriction.
  ```

- Branch 2 (`InRestriction = true` AND `Role = Store staff`):

  ```text
  Warning: Your leave dates are within 28 Nov-7 Dec. Store staff need Area Manager approval.
  ```

- Branch 3 (`InRestriction = true` AND `Role = Head office`):

  ```text
  Warning: Your leave dates are within 28 Nov-7 Dec. Head office needs department head approval.
  ```

- All other conditions:

  ```text
  OK: Your leave dates are outside the Mega Sale restriction period.
  ```

### Task 3.4 - Evaluate notice result

1. Initialize:

   - Variable: `NoticeResult`
   - Value:

     ```text
     ""
     ```

2. Add condition:

- If `LeaveDays >= 3` AND `NoticeDays >= 0` AND `NoticeDays < 14`:

  ```text
  Warning: Leave of 3 or more days needs at least 2 weeks notice.
  ```

- All other conditions:

  ```text
  OK: Notice period meets policy.
  ```

### Task 3.5 - Return consolidated result

Add **Send a message**:

```text
Leave pre-check result

Role: {Topic.Role}
Leave type: {Topic.LeaveType}
Dates: {Topic.StartDate} to {Topic.EndDate} ({Topic.LeaveDays} days)

{Topic.RestrictionResult}
{Topic.NoticeResult}

Next step: submit your leave request in MyHR.
```

---

## Task 4 - Send result email

### Task 4.1 - Add Outlook tool

1. Open **Tools** > **Add a tool**.
2. Add connector: **Office 365 Outlook** > **Send an email (V2)**.
3. Create connection if needed.
4. Set tool usage to **Only when referenced by topics or agents**.
5. Save.

### Task 4.2 - Build global email variables

Back in topic flow, create:

1. `Global.EmailSubject`:

   ```text
   "[Leave Pre-check] " & Text(Today(), "yyyy-mm-dd") & " - " & Topic.Role
   ```

2. `Global.EmailBody`:

   ```text
   "<p>Leave pre-check completed.</p>" &
   "<p><b>Role:</b> " & Text(Topic.Role) & "<br>" &
   "<b>Leave type:</b> " & Text(Topic.LeaveType) & "<br>" &
   "<b>Dates:</b> " & Text(Topic.StartDate) & " to " & Text(Topic.EndDate) & "<br>" &
   "<b>Restriction result:</b> " & Topic.RestrictionResult & "<br>" &
   "<b>Notice result:</b> " & Topic.NoticeResult & "</p>"
   ```

### Task 4.3 - Call Send an email (V2)

Set tool inputs:

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

Then send confirmation message:

```text
A pre-check summary email has been sent.
```

---

## Task 5 - End-to-end test

Run at least 3 test cases:

1. **Store staff**, annual leave during restricted period
2. **Head office**, annual leave during restricted period
3. **Sick leave** during restricted period

Use this start message each time:

```text
I want to check my leave
```

Check that:

- Restriction rule and approver are correct by role
- Notice warning appears only when applicable
- Email is sent after result output

---

## Summary

You rebuilt Ask HR in Copilot Studio and added a rule-based Leave pre-check flow:

- Structured question collection
- Date calculations and rule logic
- Consolidated result output
- Optional email handoff via Outlook connector

### Key idea

Use Agent Builder for quick natural-language setup. Use Copilot Studio topics when process order, validation, and repeated consistency matter.

---

## Note: If Outlook connector isn't available

If connector access is blocked by policy:

1. Skip Task 4.
2. Keep the pre-check result message as the final output.
3. Add this line at the end:

```text
Please copy this result and send it to your manager or HR mailbox.
```

