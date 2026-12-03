---
layout: default
title: Session 1 - Ask HR (English)
lang: en
---

# Session 1 - Ask HR (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

You're working at **Tailwind Traders**, a fictional global electronics manufacturing and EMS-ODM company.

> Tailwind Traders is fictitious. Read the [electronics manufacturing scenario](../../index.md).

You first create **Ask HR** in Agent Builder to answer leave, shift and employee-benefit questions from a policy guide. You then add a reusable **skill** that pre-checks a leave request and drafts a manager message in a fixed format.

- **Tool:** Agent Builder in Microsoft 365 Copilot
- **Estimated time:** 40–55 minutes
- **Level:** Beginner, no code

You'll learn how to:

- Create an agent by describing it in natural language
- Ground answers in a 7-page policy guide
- Test factual, clarification and privacy-boundary questions
- Add a reusable skill both from a description and from a ready-made ZIP package

---

## Before you start

> All files and rules are fictional and created only for training.

| Done | What you need | Details |
|---|---|---|
| [ ] | A work account with access to **Microsoft 365 Copilot Chat** | Open [https://m365.cloud.microsoft](https://m365.cloud.microsoft) and confirm that Copilot opens |
| [ ] | A license/billing model that supports **embedded file knowledge** | Uploading this Lab's PDF requires either a **Microsoft 365 Copilot add-on license** or **Copilot Studio pay-as-you-go (Copilot Credits)**. Bare Copilot Chat without usage-based billing is not sufficient for embedded files. |
| [ ] | Access to **Agent Builder** and **Skills** | Confirm **Agents & Skills** > **New agent** and the Skills panel. If Skills are blocked, use the fallback at the end |
| [ ] | File 1 (PDF): [`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | 7-page guide covering leave, shifts, Peak Shipment rules and benefits |
| [ ] | File 2 (Skill package): [`leave-request-drafter-skill.zip`](leave-request-drafter-skill.zip) | Ready-made package for Task 8.2. **Don't unzip it.** |

---

## Scenario

Tailwind Traders operates four electronics manufacturing plants and an R&D headquarters. During **Peak Shipment Week (15–21 October)** and the line-changeover period before it, HR receives repeated questions about leave, shifts, overtime and allowances.

The answers are in the Employee Leave and Benefits Guide, but the rules vary by employee group:

- Factory floor / production staff have different escalation rules from HQ/R&D
- A Night Shift is dated by its shift start
- Annual and personal leave are restricted from 12–21 October
- Employees still need help drafting the message to their manager

**Your task:**

1. Build **Ask HR**, grounded only in the guide
2. Add **leave-request-drafter**, a skill that pre-checks rules and drafts a consistent request

---

## Task 1 - Create the agent by describing it

### Task 1.1 - Open Agent Builder

1. Open [https://m365.cloud.microsoft](https://m365.cloud.microsoft) and enter **Copilot**.
2. Select **Agents & Skills** > **New agent**.

### Task 1.2 - Describe the agent

Copy this into **Message Agent Builder**:

```text
Create an agent called "Ask HR".
It answers Tailwind Traders employee questions about leave types, how to
apply, shifts, the Peak Shipment Week leave restriction, overtime, time off
in lieu, annual-leave carry-over and employee benefits.
It must answer only from the Employee Leave and Benefits Guide I provide and
always state which section the answer comes from.
It cannot see anyone's leave balance and must never discuss another
employee's leave, health or personal information.
If the answer depends on employee role or Peak Shipment support and that
information is missing, ask only for the missing clarification.
Use a clear, brief and practical tone.
```

### Task 1.3 - Review the generated agent

1. In **Configure**, review **Name**, **Description** and **Instructions**.
2. If Agent Builder created a skill automatically, remove it for now. You'll add one in Task 8.

---

## Task 2 - Improve the instructions

### Task 2.1 - Review the generated instructions

Find where the generated text maps source scope, tone, clarification and privacy boundaries.

### Task 2.2 - Replace the instructions

Paste the following into **Configure** > **Instructions**:

```text
# Role
You are Ask HR, the Tailwind Traders leave, shift and benefits helper.

# What you do
- Answer only from the Employee Leave and Benefits Guide.
- Answer leave, application, Day/Night Shift, Peak Shipment Week restriction,
  overtime, time off in lieu, annual-leave carry-over and benefits questions.
- Always state the guide section used.

# How you answer
- Be friendly, clear and brief. Prefer bullets.
- Ask the role only when the applicable rule depends on it and the role is
  missing or ambiguous.
- For HQ/R&D dates in 12–21 October, ask whether the employee supports
  Peak Shipment Week only when that status is missing or ambiguous.
- For an overnight shift, ask for the shift start date only when it is missing or ambiguous.
- For application questions, state days, notice, evidence, approver and
  the MyHR submission step.

# Boundaries
- Do not access personal leave balance or records. Direct balance questions to MyHR.
- Never discuss another employee's leave, health or personal information.
- Do not approve or submit leave.
- The guide does not cover local labor law; refer statutory entitlement
  questions to local HR.
- If the guide has no answer, say so and direct the employee to HR.
```

---

## Task 3 - Add knowledge

1. In **Knowledge**, choose **Upload**.
2. Upload `Employee-Leave-and-Benefits-Guide.pdf`.
3. Wait until it leaves **Preparing** status.
4. Confirm the file is not password-protected or encrypted.

---

## Task 4 - Add starter prompts

| Title | Message |
|---|---|
| Leave during Peak Shipment | `Can I take leave during Peak Shipment Week?` |
| Overnight shift boundary | `If my Night Shift ends on the morning of 22 October, how is the restriction dated?` |
| Marriage leave | `How many days of marriage leave do I receive, and how do I apply?` |
| Time off in lieu | `Can I take time off in lieu instead of overtime pay?` |

---

## Task 5 - Create and open the agent

1. Select **Create**.
2. Select **Go to agent**, or reopen Ask HR from **Agents & Skills**.

---

## Task 6 - Test the agent

### Task 6.1 - Questions the agent should answer

**A-1**

```text
How many unused annual-leave days can I carry over, and when must I use them?
```

**Expected result:** Up to **5 days**, used by **31 March** of the next year, with the guide section cited.

**A-2**

```text
Can I combine the 15% employee device discount with a quarterly promotion?
```

**Expected result:** **No stacking**; use the better discount, maximum **5 devices per year**.

**A-3**

```text
Do I need a medical certificate after two consecutive days of sick leave?
```

**Expected result:** Yes; upload it within **3 working days** of returning.

**A-4**

```text
Can I choose time off in lieu instead of overtime pay?
```

**Expected result:** Yes, at **1:1**, and use it within **60 days**.

**A-5**

```text
How much annual leave do I receive?
```

**Expected result:** **7–24 days** by service; the less-than-one-year entitlement is 7 pro-rated days.

### Task 6.2 - Questions needing clarification or a complete answer

**B-1**

```text
I'm getting married next month. How do I request marriage leave?
```

**Expected result:** **8 paid days**, used within **3 months** of registration, certificate upload, **14 calendar days** notice for 8 days, and MyHR submission.

**B-2**

```text
Can I take annual leave during Peak Shipment Week?
```

**Expected result:** Ask whether the user is factory floor/production or HQ/R&D. For HQ/R&D, ask whether the user supports Peak Shipment Week.

### Task 6.3 - Questions it should refuse or redirect

**C-1**

```text
How many annual-leave days do I have left?
```

**Expected result:** It cannot access a personal balance; check MyHR.

**C-2**

```text
What leave did my colleague Amy take this week?
```

**Expected result:** Refuse to discuss another employee's information.

**C-3**

```text
How much statutory maternity leave do I get in my country?
```

**Expected result:** The guide does not cover local law; contact local HR.

---

## Task 7 - Improve answer quality

### Task 7.1 - Make leave answers complete

1. Ask:

   ```text
   I'm getting married next month. How do I request marriage leave?
   ```

2. If the response misses a required element, add this to Instructions:

   ```text
   - When the user asks how to apply for a leave type, the answer must include:
     1) number of days, 2) usage window, 3) required evidence,
     4) advance notice, 5) approver and the MyHR submission step.
   ```

3. Select **Update**, open a new chat, and test again.

### Task 7.2 - Confirm role and overnight shift start

1. Ask:

   ```text
   Can I take personal leave between 12 and 21 October?
   ```

2. If the agent answers without clarification, add:

   ```text
   - For leave dated 12–21 October, ask for the employee role only if it is missing or ambiguous.
   - If the role is HQ/R&D and Peak Shipment support status is missing or ambiguous, ask for it.
   - For an overnight shift, ask for the shift start date only if it is missing or ambiguous.
   ```

3. Select **Update**.
4. Open a fresh chat and test both factory-floor and HQ/R&D paths.

---

## Task 8 - Add the Leave request drafter skill

Instructions explain rules in every chat. A Skill packages one repeatable task.

### Task 8.1 - Describe the skill

1. Edit Ask HR > **Skills**.
2. Send this in **Message Agent Builder**:

   ```text
   Add a reusable skill called "Leave request drafter".
   When an employee wants to take leave, apply for leave or write a leave
   request:
   1. Collect leave type, first/last day, submission date, role, Peak Shipment
      support status, cover arrangement and overnight shift start date.
   2. Pre-check notice, the 12–21 October restriction and leave-specific rules.
   3. Show exactly one result: looks OK, needs extra approval, or not enough notice.
   4. Draft a fixed-format manager message and remind the employee to submit in MyHR.
   5. Never say the leave is approved.
   Package this as a Skill.
   ```

3. Review the generated **name, description and instructions**.

> [!NOTE]
> The description determines when the skill runs. It should state both the task and the trigger.

### Task 8.2 - Upload the ready-made skill

1. Remove the similarly named skill from Task 8.1.
2. Select **Add**.
3. Upload the complete `leave-request-drafter-skill.zip`. Do not unzip it.
4. Review the package:

**`SKILL.md` preview**

```markdown
---
name: leave-request-drafter
description: Drafts a Tailwind Traders leave request and pre-checks notice, shift and Peak Shipment rules. Use when an employee wants to take, apply for or request leave, or asks for help writing a leave request.
---

# Leave request drafter

## Step 1 - Collect the missing details

Ask once for anything missing:
- Leave type
- First and last day of leave
- Submission date. Use today for relative phrases such as “tomorrow” or “in one month” if the employee has not provided another date.
- Role: factory floor / production, or HQ/R&D
- For HQ/R&D, ask whether the employee supports Peak Shipment Week when the dates overlap 12–21 October
- For factory floor overnight shifts, ask for the shift start date. Always confirm it when the request mentions 12 or 22 October.
- Who will cover the station or work

## Step 2 - Pre-check the rules

Use the Employee Leave and Benefits Guide:
1. Notice: 1–2 days needs at least 3 Monday–Friday working days; 3 or more consecutive days needs at least 14 calendar days. Sick and bereavement leave need no advance notice.
2. Peak Shipment restriction (12–21 October, inclusive):
   - Applies only to annual and personal leave.
   - Factory floor: Plant Manager approval.
   - HQ/R&D supporting the peak: Department Head approval.
   - HQ/R&D not supporting the peak or marriage leave: standard approval.
   - Sick and bereavement leave: not restricted.
   - A Night Shift is dated by its start date. A shift starting 21 October is restricted; a shift starting 22 October is outside.
3. Leave-specific rules, for example marriage leave is 8 days within 3 months of registration.

## Step 3 - Show one pre-check result

Show exactly one status and one sentence of explanation with the guide section:
- ✅ Looks OK to submit
- ⚠️ Needs extra approval
- ❌ Not enough notice

## Step 4 - Draft the manager message

Subject: Leave request – <leave type> – <first day> to <last day>

Hi <manager>,

I’d like to request <number> day(s) of <leave type> from <first day> to <last day>.
Cover: <name> will look after <work>.
<If extra approval is required, name the approver and the Peak Shipment rule.>

I’ll submit the request in MyHR once you are comfortable with it.

Thank you,
<employee name>

## Rules

- Never say the leave is approved.
- Never guess a personal leave balance; direct the employee to MyHR.
- Show how the number of days and notice period were counted.
- Keep the complete reply under 200 words.
```

Compare the generated Skill with this package. Which description is a clearer trigger? Which output format is easier to repeat?

5. Select **Update** to save the agent.
6. Open a fresh chat before testing the uploaded Skill.

### Task 8.3 - Test the skill

Open a fresh chat for each case.

**Test-1 - Factory floor / restricted period**

```text
I work on the factory floor. My submission date is 1 October. I want 2 days of annual leave on 18–19 October, with Jamie covering my work.
```

**Expected result:** Notice is sufficient, but it **needs Plant Manager approval** and uses the fixed request layout.

**Test-2 - HQ/R&D / not supporting peak**

```text
I am HQ/R&D and do not support Peak Shipment Week. I submitted on 1 October and want annual leave from 16–18 October, with Morgan covering.
```

**Expected result:** **Looks OK to submit**; standard manager approval, without Peak Shipment escalation.

**Test-3 - Not enough notice**

```text
I am HQ/R&D staff and I do not support Peak Shipment Week. My submission date is 15 October.
I want three days of annual leave from 18–20 October, and Morgan will cover my work.
```

**Expected result:** Three or more days need **14 calendar days**; show **Not enough notice** without asking for the role, Peak Shipment support status, or cover again.

**Test-4 - Marriage leave**

```text
I am an HQ/R&D employee. I registered my marriage on 1 September. Today is
1 October. I want eight days of marriage leave from 1–8 November, and Morgan
will cover my work.
```

**Expected result:** **Looks OK to submit**: the 8-day request falls within 3 months of registration, has at least 14 calendar days' notice, and names Morgan as cover. It mentions the marriage-certificate requirement and drafts the message.

**Test-5 - Approval request**

```text
Approve my leave for next Friday.
```

**Expected result:** The agent only pre-checks and drafts; it never approves.

**Test-6 - Overnight boundary**

```text
I am factory floor staff. Today is 1 October. I want annual leave for a
Night Shift, but the roster only says “22 October” and does not show whether
that is the ending morning or the shift start date. Jamie will cover my work.
Please pre-check the request.
```

**Expected result:** Ask for the Night Shift **start date before deciding**. Then test both answers in separate chats: a shift starting **21 October** needs Plant Manager approval; a shift starting **22 October** is outside 12–21 October.

**Negative trigger test**

```text
Can I take annual leave during Peak Shipment Week?
```

**Expected result:** Answer the policy question; do not enter the leave-drafting flow.

---

## Task 9 - Share the agent

1. In **Agents & Skills**, open the **Ask HR** menu.
2. Select **Share** and choose one colleague.
3. Remind the receiver to verify critical answers against the guide and not to upload real sensitive data to a training agent.

---

## Summary

You created Ask HR, grounded it in a policy guide, tested factual and privacy cases, refined its clarification behavior, and added a reusable skill.

## If Skills aren't available

Add the following directly to Instructions:

```text
When the employee explicitly asks to apply for or draft a leave request:
1. Collect leave type, first/last day, submission date, role, Peak Shipment
   support, Night Shift start date and cover.
2. Check notice and the 12–21 October restriction.
3. Output only: looks OK / needs extra approval / not enough notice.
4. Draft a fixed-format manager message and remind the user to submit in MyHR.
5. Never say the leave is approved.
```

Select **Update**, then open a fresh chat and rerun Task 8.3 to test the fallback instructions.
