---
title: Tailwind Traders Electronics Manufacturing Labs
lang: en
---

# Tailwind Traders Electronics Manufacturing Labs

**English** \| [繁體中文](zh-tw/index.md) \| [简体中文](zh-cn/index.md)

[← Back to the MS-4019 Lab hub](../index.md)

Welcome to **Tailwind Traders Electronics Manufacturing Labs**. This track uses a fictional global electronics manufacturing and EMS-ODM company. First, use the five M02 prebuilt agents in Microsoft 365 Copilot to analyze suppliers, research ramp readiness, improve prompts, stress-test proposals, and refine communications. Then use Agent Builder to build agents that answer HR questions, analyze line-performance data, and produce a fixed-format daily report. No coding is required.

## Lab scenario

Tailwind Traders operates four Final Assembly and Test (FATP) plants in Taoyuan, Hsinchu, Kaohsiung, and Penang, plus a headquarters and R&D center. Every year, 15–21 October is **Peak Shipment Week**, with line changeover and material preparation on 12–14 October.

During this peak period, production, supply chain, quality engineering, industrial engineering, HR, and operations-analysis teams need:

- Consistent, traceable answers to HR policy questions
- Correct interpretation of 2,800 day- and night-shift production records
- Daily line flash reports in the same format
- A clear distinction between "analyze once" and "reusable business rules"

> [!IMPORTANT]
> Tailwind Traders and all plants, people, policies, products, dates, and figures are fictional and created only for training.

## Session 0 - Prebuilt Agents

| Agent | Electronics Manufacturing scenario | Lab |
|---|---|---|
| Analyst | Analyze 360 Q3 IQC and OTD audits across four FATP plants and ten suppliers | [Open](session-0-analyst/en/index.md) |
| Researcher | Build a cited readiness brief for AI-server and automotive-electronics ramp-up, supplier risk, and public trends | [Open](session-0-researcher/en/index.md) |
| Prompt Coach | Turn night-shift handoff and supplier issues into actionable, testable prompts | [Open](session-0-prompt-coach/en/index.md) |
| Idea Coach | Stress-test an AOI and rapid-changeover pilot for TW-C2 and MY-P4 | [Open](session-0-idea-coach/en/index.md) |
| Writing Coach | Rewrite a Tier-1 customer schedule notice and a cross-plant changeover memo | [Open](session-0-writing-coach/en/index.md) |

## Session 1 - Agent Builder

### Ask HR

- [Open the lab](session-1-ask-hr/en/index.md)
- Build an HR agent that answers only from the Employee Leave & Benefits Guide.
- Add a leave-request-drafter skill to pre-check notice periods, shift patterns, and Peak Shipment leave restrictions.

### Factory Performance Analyst

- [Open the lab](session-1-factory-performance-analyst/en/index.md)
- Analyze seven days of production data containing 2,800 rows and 50 SKUs.
- Compare the built-in Analyst, a custom agent, and an agent plus a fixed-format skill.

## Before you start

| You need | Session 0 - Prebuilt Agents | Ask HR | Factory Performance Analyst |
|---|:---:|:---:|:---:|
| A work account with access to Microsoft 365 Copilot Chat | ✅ | ✅ | ✅ |
| Access to the required prebuilt agent (Analyst, Researcher, Prompt Coach, Idea Coach, or Writing Coach; availability depends on licensing, rollout, and admin policy) | ✅ | – | – |
| Ability to upload or read offline the fictional Excel, PDF, and Word files supplied by the lab | ✅ | – | – |
| A **Microsoft 365 Copilot license** or **Copilot Studio pay-as-you-go (Copilot Credits)** that supports embedded PDF and Excel knowledge | – | ✅ | ✅ |
| Free Copilot Chat without metering | Session 0 fallback steps only, when they do not use Work sources | ❌ | ❌ |
| Agent and Skills features in Agent Builder | – | ✅ | ✅ |
| Built-in Analyst (requires Microsoft 365 Copilot) | Analyst lab | – | Round 1 |
| Code Interpreter or data-analysis capability | Depends on the agent's capability | – | ✅ |
| The files or Skill ZIP supplied by the lab | ✅ | ✅ | ✅ |
