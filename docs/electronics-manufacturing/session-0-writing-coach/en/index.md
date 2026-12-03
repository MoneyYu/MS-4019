---
layout: default
title: Session 0 - Writing Coach (English)
lang: en
---

# Session 0 - Writing Coach (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

Use **Writing Coach** to revise two rough factory communications for three audiences: a customer, shift supervisors and the VP of Operations. Allow **25–30 minutes**.

> Tailwind Traders, the product and these drafts are fictional and for training only. Do not upload real customer communications. See the [electronics manufacturing scenario](../../index.md).

## Before you start

1. Download [Factory-Comms-Draft-Pack.docx](Factory-Comms-Draft-Pack.docx). It contains a Tier-1 customer schedule notice and a cross-plant line-change memo.
2. Open [Microsoft 365 Copilot](https://m365.cloud.microsoft). Try **Agents** in the left navigation. If it is missing, look under **More/All agents → Built by Microsoft**. Find **Writing Coach**, add it first if offered, then start a conversation and attach the file if supported. Menu names and features vary by tenant and rollout.
3. If attachments are unavailable, paste both excerpts under **Source text (no upload needed)** into the same conversation. Use the same task prompts either way.

## Scenario

Ahead of **Peak Shipment Week (15–21 October)**, the `TT-NET-800G Optical Transceiver` schedule may be affected by a lens issue and line changes. The Tier-1 customer needs an honest update; supervisors need an actionable checklist for the 12–14 October line-change window. Use the two drafts as the only factual source.

### Source text (no upload needed)

These are the rough message excerpts from **Factory Communications Draft Pack**, Drafts 1 and 2. The instruction below Draft 2 in the pack also requires a named owner at each plant.

```text
Draft 1 — Tier-1 customer schedule update
Subject: TT-NET-800G issue / revised ETA TBD
Due to the lens issue and line changes, our shipment for TT-NET-800G Optical Transceiver may move. The current internal impact is 48 hours, but this is not approved yet and TW-C2 QE is still reviewing the containment. There is no evidence of customer escape. Please do not contact other suppliers. We will provide another update when possible.
```

```text
Draft 2 — Cross-plant line change memo
For 12–14 October, all plants should change the lines and make sure materials are there. Night shift people need training for AOI and L2-NET. If something fails, stop and tell somebody. The go/no-go is at 20:00 but some plants said they cannot confirm because shift plans are not final. MY-P4 needs local approval and TW-C2 has the first customer lot.
Draft 2 instruction from the pack: Each plant must assign a named owner.
```

## Task 1 - Rewrite the Tier-1 customer notice

```text
Act as my writing coach. Use Draft 1 only. Briefly flag the defensive wording, then rewrite the subject and notice to be transparent, calm and solution-oriented. Keep TT-NET-800G Optical Transceiver, the lens issue and line changes, the possible 48-hour impact as an unapproved internal estimate, TW-C2 QE's ongoing containment review and the fact that there is no evidence of customer escape. State what is known, what's still under review and that another update will follow, without inventing timing. Remove the instruction about contacting other suppliers. Don't give a final ship date, guarantee there was no escape, or make a liability commitment.
```

## Task 2 - Turn the line-change memo into a checklist

```text
Use Draft 2 only. Convert the 12–14 October memo into a supervisor checklist with sections for before changeover, the 20:00 go/no-go check and what to do if a check fails. Preserve material readiness, night-shift training for AOI and L2-NET, a named owner at each plant, the unresolved shift plans, MY-P4 local approval and TW-C2's first customer lot. Keep “stop and notify” if a check fails. Mark the notification recipient and any other missing assignment “to confirm” rather than inventing names, approvals or sign-offs.
```

## Task 3 - Prepare three bullets for the VP

```text
Give the VP of Operations exactly three bullets, based on the two drafts: (1) customer impact and what is not confirmed, (2) 12–14 October readiness and the 20:00 gate, and (3) the open approvals or decisions to chase. Put the key point first in each bullet. Don't add facts, assign named individuals or promise a date.
```

## Expected result

| Output | Check before sharing |
|---|---|
| Customer notice | Shows the possible **48-hour** impact and that it is not approved; retains TW-C2 QE's review and does not turn “no evidence” into a guarantee |
| Supervisor checklist | Preserves **12–14 October** and **20:00**, a named owner per plant, readiness and training checks, the stop-and-notify instruction, `MY-P4` local approval and `TW-C2`'s first customer lot |
| VP summary | Exactly three bullets covering the impact, readiness and decisions still open, without new commitments |

Compare each rewrite with the rough draft. Highlight one phrase that reads better and one unchanged fact in each output.

## Boundaries

Writing Coach changes tone, structure and clarity; it does not verify operations, approve a shipment or determine liability. Do not invent a final ship date or any liability or compensation commitment to the customer. Treat the results as unsent drafts for the appropriate human reviewers.

## Summary

The audience changes the format, not the underlying facts. Compare all three versions with the source, with special attention to estimates, approvals and other open items.

## Note: If Writing Coach isn't available

Paste both source excerpts into standard Copilot Chat and use the same prompts; no upload is needed. If available, the [official Writing Coach template in Agent Builder](https://learn.microsoft.com/plugins/agent-template-writing-coach) is another option. If neither route works, have the instructor lead a manual rewrite and compare both drafts against the checks above.
