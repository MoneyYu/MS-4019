---
layout: default
title: Session 0 - Prompt Coach (English)
lang: en
---

# Session 0 - Prompt Coach (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

Use **Prompt Coach** to improve a handoff prompt, then run a controlled before-and-after comparison in **Copilot Chat**. Allow **20–30 minutes**. There is no download.

> Tailwind Traders and the handoff log are fictional and for training only. Do not paste real shift records. See the [electronics manufacturing scenario](../../index.md).

## Before you start

Open [Microsoft 365 Copilot](https://m365.cloud.microsoft). Try **Agents** in the left navigation. If it is missing, look under **More/All agents → Built by Microsoft**. Find **Prompt Coach** and add it first if offered. Menu names and availability vary by tenant and rollout.

## Scenario

You are preparing the morning handoff for `TW-C2` Hsinchu on `L2-NET` (5G & Networking) during the 12–14 October line-change window, ahead of **Peak Shipment Week (15–21 October)**. Use the same log below in both test chats. The IDs are there so you can trace statements back to the source.

```text
TW-C2 L2-NET night-shift handoff anomaly log | 12–13 October, local time | fictional
H01 | 12 Oct 19:45 | Shift lead checked the changeover plan; two tasks remained open.
H02 | 12 Oct 20:00 | Go/no-go check: hold customer-lot release pending QE review.
H03 | 12 Oct 20:25 | AOI station 2 loaded the prior recipe; operator stopped verification.
H04 | 12 Oct 20:40 | Maintenance restored the intended recipe; recheck was pending at that time.
H05 | 12 Oct 21:15 | Verification run: 6 of 40 boards flagged by AOI; actual defect count not confirmed.
H06 | 12 Oct 21:35 | QE held lot NET-P07 for manual recheck; no release was logged.
H07 | 12 Oct 22:10 | Stores found one label mismatch in kit K-12 and held the kit.
H08 | 12 Oct 23:05 | Rework bench reported an intermittent scanner fault; no owner was recorded.
H09 | 13 Oct 00:20 | Night-shift training log: 8 of 10 operators checked off; 2 pending.
H10 | 13 Oct 01:15 | Maintenance closed the station 2 recipe recheck on a non-customer test lot.
H11 | 13 Oct 03:00 | Stores confirmed the corrected label and released kit K-12.
H12 | 13 Oct 05:40 | QE noted NET-P07 recheck still open; next review set for 07:30.
H13 | 13 Oct 06:00 | Morning handoff: scanner owner not recorded; customer-lot release not recorded.
```

## Task 1 - Write a vague prompt, then get coaching

Write or select one deliberately vague request. Use the first one for the main exercise; the other two are extra practice.

```text
Summarize last night's issues.
Tell me whether the line is ready.
Write a quick update about the material problems.
```

Send the following to Prompt Coach, replacing the bracketed field with your first draft. Attach no other sources.

```text
Coach me on this prompt: [paste the vague prompt]. Don't perform the analysis. Help me rewrite it using Goal / Context / Source / Format / Constraints. The goal is the morning handoff for the TW-C2 L2-NET supervisor. The only source will be the pasted fictional log with H01–H13 entries. Have the rewritten prompt request a short status and an action table with issue, latest verified state, owner or “not recorded,” next check and evidence ID. Preserve chronology, distinguish closed from open, and don't infer verified defects or authorize release. Explain the two most useful changes.
```

## Task 2 - Run a fair comparison in Copilot Chat

1. In a **fresh standard Copilot Chat conversation A**, send only the original vague prompt plus the entire log.
2. In a **different fresh standard Copilot Chat conversation B**, send only the optimized prompt plus the **identical** log. Keep the same source settings for both chats. Do not carry over any previous answer or add facts.
3. Compare the first replies: Can you trace the status to log IDs? Is it obvious which items are open or resolved? Are missing owners, defects and release status handled without guessing? Record one improvement and one thing you would still change.

## Task 3 - Save a reusable weekly template

Ask Prompt Coach to turn your optimized prompt into a weekly ramp-readiness template. Check that the result has replaceable fields, not just this week's plant and log.

```text
Turn the optimized handoff prompt into a reusable weekly ramp-readiness template; don't run it. Use these replaceable fields:
Goal: Prepare the readiness handoff for [audience and decision].
Context: [week or cutoff], [plant / line], [readiness window].
Source: Use only [approved log or snapshot pasted here]; cite entry IDs.
Format: Give a short readiness status and a table: risk | latest state | owner | next check | evidence ID.
Constraints: Distinguish open, closed and unknown. Mark missing owners or dates “not recorded.” Do not infer metrics, approvals or release status.
```

## Task 4 - Coach two more manufacturing prompts

For each practice case, paste its fictional source block and coaching prompt into Prompt Coach. Review the rewritten prompt and record **one expected improvement per case**. Do not execute either rewritten prompt or run another A/B test.

### A. Analyze an IQC snapshot

```text
Fictional 8 October snapshot — TW-C2 Hsinchu | L2-NET | VanguardOptics
Q01 | IQC inspected 12 incoming lots. Three were held for Quality Engineering review; no release was recorded in this snapshot.
Q02 | 6,000 units were inspected; 15 were confirmed nonconforming, counted once each. The snapshot reports 2,500 defect PPM.
Q03 | 7 of the 10 deliveries due by the snapshot cutoff arrived on time; the snapshot reports 70% OTD.
Q04 | Lead-time variance versus plan for four sampled receipts: +2, +3, 0 and +1 days; positive means late.
Q05 | Not supplied: individual delivery timestamps, lot-to-delivery mapping, unit prices, warranty costs or live MES data.
```

```text
Vague prompt: Analyze the supplier's quality and delivery.
Rewrite the vague prompt for Goal / Context / Source / Format / Constraints. Return only the revised prompt; do not calculate or analyze the snapshot. The goal is to help Supplier Quality review the fictional TW-C2 L2-NET VanguardOptics snapshot. Use only Q01–Q05. In the later analysis, require a check of the held-lot share, defect PPM, OTD and mean lead-time variance for the four sampled receipts. Ask for an auditable table with metric, source ID, inputs and formula (including denominator), result and units, and limitation. Keep lot, unit and delivery denominators separate. Label unsupported conclusions “not available.” Do not invent costs, MES data or live plant status.
```

Check whether the revised prompt makes each result traceable to a source ID and the correct denominator. Record one improvement you expect, such as not using inspected lots to calculate OTD.

### B. Draft a supplier corrective action request (SCAR)

```text
Fictional SCAR background — TW-S3 Kaohsiung | L4-AUT | NovaCap
S01 | On 9 October, receiving confirmed that the lot code on two capacitor-kit cartons did not match the supplier packing list. A part mix-up or product defect has not been confirmed.
S02 | Quality Engineering held both cartons pending a traceability check. This record shows no release or approved disposition.
S03 | No interim 8D response has been received; the root cause is not confirmed.
S04 | Request acknowledgment, affected lot IDs and quantities, containment and traceability actions, and the 8D status and next steps. The SCAR follow-up owner and response due date are not yet approved.
```

```text
Vague prompt: Write the supplier a SCAR notice.
Rewrite the vague prompt for Goal / Context / Source / Format / Constraints. Return only the revised prompt; do not draft or send the notice. Have the later draft use only S01–S04 and separate confirmed observations and containment status, requested supplier actions and response fields, and open items. Leave the follow-up owner and response due date as placeholders marked “to confirm.” Use a neutral, collaborative tone. Do not allege a cause or fault, assign liability, or promise approval or release.
```

Check whether the revised prompt keeps the verified label mismatch separate from the unconfirmed cause and leaves the owner and due date open. Record one improvement you expect in the later draft.

## Expected result

The optimized prompt should make the output easier to audit. Check that the answer keeps `NET-P07` on hold with the 07:30 review (`H06`, `H12`–`H13`), marks `K-12` resolved (`H11`), and leaves the scanner owner unassigned (`H08`, `H13`). Six AOI flags are **not** six confirmed defects. The original prompt may still produce a good answer; score the two replies against the same criteria rather than assuming a winner.

## Boundaries

Prompt Coach helps you **write** prompts; it does not execute this handoff analysis. The test replies come from Copilot Chat. Neither tool can validate plant conditions or make a release decision. A human supervisor or quality owner must check the actual records and authorize any action.

## Summary

Change one variable—the prompt—and keep the source fixed. Save the structure that makes the output more useful and easier to verify.

## Note: If Prompt Coach isn't available

Ask standard Copilot Chat to critique the prompt without doing the handoff analysis, or use the [official Prompt Coach template in Agent Builder](https://learn.microsoft.com/plugins/agent-template-prompt-coach) if available. If neither route works, have the instructor help rewrite the vague prompt and compare what the two prompts ask for; if Chat is available, still run both tests in fresh conversations.
