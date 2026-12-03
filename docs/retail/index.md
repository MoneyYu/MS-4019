---
title: Build Your Own Agents with Microsoft 365 Copilot
lang: en
---

# Build Your Own Agents with Microsoft 365 Copilot

**English** \| [繁體中文](zh-tw/index.md) \| [简体中文](zh-cn/index.md)

[← Back to MS-4019 lab hub](../index.md)

Welcome! In these hands-on labs, you build AI agents for Tailwind Traders, a simulated health and beauty retailer.

> [!NOTE]
> This Retail track's Session 1 and Session 2 content is copied from [kristenchan/Agent-Retail](https://github.com/kristenchan/Agent-Retail) at commit [`8ff3780634b7e776f39360eb6f8904806a47b842`](https://github.com/kristenchan/Agent-Retail/commit/8ff3780634b7e776f39360eb6f8904806a47b842). It is included in this repository with the source author's authorization. Internal Markdown links are normalized for GitHub and the future Jekyll site; the original Session 1 and Session 2 binary lab assets remain byte-for-byte unchanged.
>
> **Session 0 - Prebuilt Agents** is an original extension created in this repository for the MS-4019 M02 learning objectives. It uses separate Retail scenarios and newly generated assets; it does not replace or alter the authorized Session 1 and Session 2 content above.

- **Session 0 - Prebuilt Agents:** Practice Analyst, Researcher, Prompt Coach, Idea Coach and Writing Coach with fictional Tailwind Traders Retail tasks.
- **Session 1 - Agent Builder:** Build selected agents that answer questions and analyze data, and extend them with skills, without writing code.
- **Session 2 - Copilot Studio:** Build process-driven agents that collect information, apply rules, and take action.

## Before you start

| You need | Session 0 | Session 1 | Session 2 |
|---|---|---|---|
| A work account with access to Microsoft 365 Copilot Chat | ✅ | ✅ | ✅ |
| Required prebuilt agent access (availability depends on license, rollout and admin policy) | ✅ | – | – |
| Access to **Agent Builder** in Microsoft 365 Copilot | – | ✅ | – |
| Access to **Copilot Studio** and an environment you can build in (for example, a developer environment) | – | – | ✅ |
| Download the fictional files listed in each lab page | ✅ | ✅ | ✅ |
| The built-in **Analyst** agent (requires a Microsoft 365 Copilot license) | Analyst lab | Optional | – |
| An Outlook mailbox (only for the optional email step) | – | – | Optional |

---

## Lab scenario

Tailwind Traders runs physical stores and an online shop. During **Mega Sale Week** (December 1-7), teams across HR, Store Operations, Trading & Merchandising, Marketing, Customer Service, and Finance all need faster answers and more consistent execution.

### About Tailwind Traders

Tailwind Traders is a health and beauty retailer operating both physical stores and an online shop. It offers a wide range of products, including skincare, cosmetics, personal care, health and wellness products, and its own-brand collections.

Customers can shop in-store or online, and many are members of the Tailwind Rewards loyalty programme.

Behind every store visit, many teams work together:

| Team | What they do |
|---|---|
| Store Operations | Run the stores day to day: displays, checkout, stock and customer service on the floor |
| Trading & Merchandising | Choose products, plan stock and set up promotions with suppliers |
| Marketing | Plan campaigns, social media and member communications |
| Customer Service | Answer customer questions and complaints across channels |
| HR | Look after people: staffing, leave, benefits and training |
| Finance | Track sales, margins and promotion results |

### The event: Mega Sale Week

Every year, from 1 to 7 December, Tailwind Traders runs Mega Sale Week, a 7-day storewide sale (fictional). It includes storewide discounts, double Tailwind Rewards points and limited-edition bundles. You can do these labs at any time of year: the sale dates repeat every year, and no lab depends on a specific year.

For the business, this is the busiest week of the year. Every team is involved at the same time and everyone has questions:

- **Store Operations:** "When does the display need to be ready?"
- **Trading & Merchandising:** "Which items are excluded from the discount?"
- **Marketing, Customer Service:** "Can members use an e-coupon on top of the sale price?"
- **Finance:** "How did day one perform?"
- **Everyone:** "Can I take annual leave during the sale?"

That makes it the perfect place to see how AI agents can help.

> [!IMPORTANT]
> **Tailwind Traders** is a simulated company used for these labs. All policies, people, figures, and data are fictional and created for training only.

Use the links in **Labs by session** to open the English lab directly.

Each lab page has the language options immediately below its title.

## Labs by session

### Session 0 - Prebuilt Agents

| Agent | Retail scenario | Lab |
|---|---|---|
| Analyst | Analyze 360 Tailwind Rewards survey responses, pickup delays and channel satisfaction | [Open](session-0-analyst/en/index.md) |
| Researcher | Build a cited Mega Sale omnichannel readiness brief from a fictional internal pack and external trend research | [Open](session-0-researcher/en/index.md) |
| Prompt Coach | Turn vague store-operations requests into reusable, testable prompts | [Open](session-0-prompt-coach/en/index.md) |
| Idea Coach | Stress-test a Platinum member pre-sale and two-hour pickup proposal | [Open](session-0-idea-coach/en/index.md) |
| Writing Coach | Refine a store-manager notice and a Tailwind Rewards member preview | [Open](session-0-writing-coach/en/index.md) |

Each Session 0 page includes fallback steps for tenants where an agent is unavailable.

---

### Session 1 - Agent Builder (Ask HR)

- [Go to lab](session-1-ask-hr/en/index.md)

**Scenario**  
HR spends about 20% of each day answering the same leave questions. The answers are in a long HR guide, and some rules depend on whether you work in a store or at head office. Employees also need help writing leave requests before they submit them in MyHR, the company's HR system.

It gets even busier before Mega Sale Week, when HR hears the same questions from every part of the business:

- Can I take leave during the sale?
- Can I take time off instead of overtime pay?
- Can I use my staff discount on sale items?

**Why this agent?**  
Build Ask HR, an agent that answers leave and benefits questions from the HR guide, and helps employees prepare leave requests that follow the rules.

- **Who it's for:** Every employee: store staff, store managers and head office teams
- **What it uses:** The Employee Leave & Benefits Guide
- **What it does:**
  - Answers leave and benefits questions, and names the section of the guide
  - Asks whether you work in a store or at head office when the rules differ
  - Drafts a leave request and checks it against the rules
- **What changes:** Employees get answers in seconds, any time. HR answers fewer repeated questions, and leave requests follow the rules the first time.

---

### Session 1 - Agent Builder (Sale Performance Analyst)

- [Go to lab](session-1-sale-performance-analyst/en/index.md)

**Scenario**  
Every store's sales are recorded in one spreadsheet. A sales analyst spends about an hour every morning turning it into a sales summary for Management.

It gets even busier during Mega Sale Week, when everyone wants answers from the data every day:

- the best day and the top products
- the stores running out of stock
- a quick summary for Management each morning

**Why this agent?**  
Build Sale Performance Analyst, an agent that analyses Mega Sale sales data using Tailwind Traders' business rules, and creates the daily flash report for Management.

- **Who it's for:** Finance, Trading & Merchandising, Store Operations, Marketing and Management
- **What it uses:** The Mega Sale sales data (an Excel file with one row per product, store and day)
- **What it does:**
  - Answers questions about sales, products and stores, using Tailwind Traders' business rules (for example, low stock means fewer than 20 units)
  - Calculates every number with code and shows charts
  - Creates the daily flash report for Management in a fixed layout
- **What changes:** Everyone gets answers based on the company's own rules, with numbers that are calculated, not estimated. Management gets the same flash report layout every morning.

Microsoft 365 Copilot already has a built-in Analyst. In this lab, you analyze the same file three ways (with Analyst, with your own Sale Performance Analyst, and with your agent plus a daily flash report skill) and decide which tool fits which job.

---

### Session 2 - Copilot Studio (Ask HR)

- [Go to lab](session-2-ask-hr/en/index.md)

**Scenario**  
Employees still ask the same leave and benefits questions, and HR still spends significant time handling repeat requests. During Mega Sale Week, question volume increases and policy checks become more time-sensitive.

**Why this agent in Session 2?**  
Build the Leave Pre-check flow in Copilot Studio so the agent can collect leave details in a fixed sequence, apply date calculations and business rules, and produce a consistent pre-check result before submission.

- **Who it's for:** Employees preparing leave requests, and HR teams that review policy-compliant submissions
- **What it uses:** The Employee Leave & Benefits Guide and structured decision logic in Copilot Studio
- **What it does:**
  - Collects leave request details through a guided flow
  - Applies rule checks (including timing and policy conditions)
  - Produces a consistent pre-check outcome for the employee
- **What changes:** Fewer incomplete or out-of-policy requests reach HR, and employees get clear guidance before formal submission.

---

### Session 2 - Copilot Studio (Mega Sale Assistant)

- [Go to lab](session-2-mega-sale-assistant/en/index.md)

**Scenario**  
The Store Operations team at head office answers about 50 questions a day from stores, by phone and Teams. The answers are spread across a playbook, a store guide and an FAQ, so people call or message head office and wait for a reply.

It gets even busier during Mega Sale Week, when the number of questions triples:

- When must the display be ready?
- Which items are excluded?
- Can a coupon be used on top of the sale price?

**Why this agent?**  
Build Mega Sale Assistant, an agent that answers Mega Sale questions from the official sale documents, and gives store teams step-by-step procedures for store problems.

- **Who it's for:** Everyone working on Mega Sale Week: store teams, store managers and head office teams such as Store Operations, Trading & Merchandising, Marketing, Finance and Customer Service
- **What it uses:** The Mega Sale Playbook, the Store Execution Guide and the Mega Sale FAQ
- **What it does:**
  - Answers questions about the sale, and names the source document
  - Gives store teams a step-by-step procedure for store problems: what to do now, who approves and when to escalate
  - Says when the documents don't cover a question, and suggests who to ask
- **What changes:** Every team has one place to ask. Head office gets fewer repeated calls and messages, and every store handles the same problem in the same way.
