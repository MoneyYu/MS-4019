---
layout: default
title: Session 0 - Prompt Coach (English)
lang: en
---

# Session 0 - Prompt Coach (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

Use **Prompt Coach** to improve a vague request, then test the original and revised prompts in **Copilot Chat**. Practice rewriting two more prompts without running them. Prompt Coach helps write prompts; it does not analyze the notes for you. **Estimated time: 20–30 minutes.**

> Tailwind Traders is a fictional health and beauty retailer. The notes below are fictional and for training only. See the [company introduction](../../index.md).

## Before you start

1. Sign in to [Microsoft 365 Copilot](https://m365.cloud.microsoft) with a training account. Try **Agents** in the left pane and open **Prompt Coach**. If it isn't listed, try **More/All agents → Built by Microsoft**. You may need to add the agent first. Labels and availability may vary by tenant, license, or rollout.
2. Confirm you can start a new standard **Copilot Chat** conversation. No downloads or attachments are needed.

## Scenario

Store Operations is preparing for **Mega Sale Week (1–7 December)**. It needs a short readiness handoff for the managers of S06 (Central) and S07 (South). Use the same fictional notes in both test chats.

### Shared source: S06 and S07 Mega Sale readiness notes

```text
S06 and S07 Mega Sale readiness notes
Mega Sale Week runs 1–7 December.
S06 (Central): the pickup counter sign has been printed but hasn't been put up.
S06: evening pickup cover hasn't been confirmed.
S06: the store manager will check the evening roster by 28 November.
S06: the shift lead will put up the pickup sign by 29 November.
S07 (South): the morning pickup team has completed briefing.
S07: the backup pickup location has not been chosen.
S07: a shared exclusion list is still awaiting review.
S07: no owner or deadline was recorded for choosing the backup location.
Both stores: report coupon stacking conflicts to Store Operations.
Both stores: member eligibility and pickup terms are not yet approved.
Both stores: the Campaign Manager's approval date is not recorded.
Audience for the handoff: the S06 and S07 store managers.
```

## Task 1 - Start with a vague prompt

Use the **first** request as the before prompt for the comparison. The other two are extra practice; don't run them in the comparison chats.

```text
Summarize these readiness notes.
```

```text
Tell me what to do about pickup.
```

```text
Write something about coupon issues.
```

## Task 2 - Ask Prompt Coach to improve the request

Send this to **Prompt Coach**, not to the comparison chats:

```text
Improve this prompt, but don't execute it: "Summarize these readiness notes."
Goal: give the S06 and S07 store managers a readiness handoff before Mega Sale Week.
Context: show what is ready, what is still open, and what needs escalation.
Source: use only the S06 and S07 Mega Sale readiness notes I will paste into Copilot Chat.
Format: a one-sentence lead and a table with Store, Status or issue, Next action, Owner and Due date.
Constraints: mark missing values "Not recorded"; don't invent dates, owners or approvals. Keep the output under 180 words.
Return a ready-to-copy prompt and explain the biggest improvement in one sentence.
```

If asked what the source contains, paste the shared notes into Prompt Coach. Then ask for a reusable version:

```text
Turn the revised prompt into a weekly Store Operations template. Keep the Goal, Context, Source, Format and Constraints sections. Use placeholders for the reporting window, stores, audience and notes. Return only the template, without filling it in or summarizing the notes.
```

## Task 3 - Run a fair before-and-after test

1. Start a **fresh standard Copilot Chat conversation A**. In one message, paste the original vague prompt, a blank line, then the **entire shared source**.
2. Start a separate **fresh standard Copilot Chat conversation B**. In one message, paste the optimized prompt, a blank line, then **the same entire source, unchanged**. If the optimized prompt has a notes placeholder, replace it with the shared source instead of adding it twice.
3. Use the same Chat mode or source settings in both. Save the first responses before sending any follow-ups. For each check below, mark which response does better and cite one example from that response.

| What to compare | What to look for |
|---|---|
| Structure | A quick lead and a table a store manager can scan. |
| Specificity | S06 roster check by 28 November and pickup sign by 29 November. |
| Missing information | No owner or date invented for S07's backup location. |
| Boundaries | Member terms remain unapproved; coupon conflicts go to Store Operations. |

## Task 4 - Rewrite two other approved prompts

For each scenario, paste its source block and coaching request into **Prompt Coach**. Review the two rewritten prompts and record one improvement for each. Do not execute either prompt or repeat the A/B test.

### Member-tier promotion analysis

Marketing wants to decide which Tailwind Rewards tier to follow up with after a small test. This fictional snapshot is the only evidence for the later analysis.

```text
Tailwind Rewards — fictional three-day coupon test
Tier | Invited members | Members who redeemed
Blue | 120 | 24
Gold | 80 | 28
Platinum | 40 | 18
Within each tier, each member was counted once. The snapshot contains no cost or margin data.
```

```text
Rewrite this vague prompt without executing it: "Tell me which member tier did best."
Goal: help Marketing decide which tier to investigate next based on coupon redemption.
Context: this is a three-day test, not a financial performance report.
Source: use only the fictional Tailwind Rewards snapshot I pasted. In the later analysis, calculate each tier's redemption rate as members who redeemed divided by invited members.
Format: request a decision-ready table showing tier, invited count, redeemer count, redemption rate, and suggested follow-up.
Constraints: separate what the counts and rates show from what is unknown. Mark cost and margin as unknown; do not infer profitability or invent data. Return only the rewritten prompt with the five sections above.
```

Inspect the rewrite. One expected improvement: it defines what “did best” means by specifying the redemption-rate denominator, without treating a higher rate as evidence of higher profit.

### Store manager weekly report

The S06 and S07 store managers need a weekly update they can use at a shift briefing. This excerpt is from the shared readiness notes above; the full shared notes remain the only source for the later report.

```text
Mega Sale Week runs 1–7 December.
S06: the store manager will check the evening roster by 28 November.
S06: the shift lead will put up the pickup sign by 29 November.
S07: the backup pickup location has not been chosen.
S07: no owner or deadline was recorded for choosing the backup location.
Both stores: report coupon stacking conflicts to Store Operations.
Both stores: member eligibility and pickup terms are not yet approved.
```

```text
Rewrite this vague prompt without executing it: "Write my weekly store report."
Goal: give the S06 and S07 store managers an actionable weekly update.
Context: the managers will use it in a shift briefing before Mega Sale Week.
Source: use only the full S06 and S07 Mega Sale readiness notes, not other weeks or sources.
Format: request a short overview and an action table grouped by store, with Action, Owner and Due date.
Constraints: preserve 1–7 December, the two documented November deadlines, the escalation contact, and the unapproved status of member terms. Mark missing owners and due dates "Not recorded"; do not invent facts or approvals. Return only the rewritten prompt with the five sections above.
```

Inspect the rewrite. One expected improvement: it keeps S06's recorded owners and dates while explicitly marking the missing owner and deadline for S07's backup pickup location.

## Expected result

You have two responses based on identical notes, a reusable weekly-ops template, and two additional prompts you reviewed without running. The optimized response in Task 3 should be easier to act on, but check for inaccuracies in both. Your evidence is a specific comparison, not a claim that one prompt always wins.

## Boundaries

Prompt Coach improves prompts. Copilot Chat runs them. Neither can confirm staffing assignments, approvals, or dates that aren't in the source.

## Summary

Keep the template and one example showing how your revised prompt changed the answer. Reuse the template by replacing the notes and audience, not by carrying forward old facts.

## Note: If Prompt Coach isn't available

Use standard **Copilot Chat** in a separate coaching conversation with the Task 2 and Task 4 prompts, or use Microsoft's [Prompt Coach template for Agent Builder](https://learn.microsoft.com/plugins/agent-template-prompt-coach) if your tenant allows it. If neither is usable, the instructor can build the revised prompt with the class from the five fields and lead a manual comparison of the handoffs someone might write from each prompt using the same notes. Review the Task 4 rewrites without executing them.
