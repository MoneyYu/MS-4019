---
layout: default
title: Session 0 - Researcher (English)
lang: en
---

# Session 0 - Researcher (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Retail Labs](../../index.md)

## About this lab

Use the prebuilt **Researcher** agent in Microsoft 365 Copilot to produce a full cited report, check its sources privately, and turn the corrected report into a one-page decision brief. **Estimated time: 25–35 minutes.**

> Tailwind Traders is a fictional health and beauty retailer. The briefing pack, including its benchmark appendix, is fictional and for training only. See the [company introduction](../../index.md).

## Before you start

> [!IMPORTANT]
> A prompt that limits sources is not a data isolation control. If strict isolation is required, use a training tenant that contains only fictional data or disable **Work** sources where supported. If neither is possible, use the manual fallback. Don't attach live work or personal data.

1. Sign in to [Microsoft 365 Copilot](https://m365.cloud.microsoft) with a training account. Try **Agents** in the left pane and open **Researcher**. If it isn't listed, try **More/All agents → Built by Microsoft**. Depending on rollout, it may also be under **Home → + → Insights**. Labels and availability may vary by tenant, license, or rollout.
2. Confirm that public web search is both **enabled and allowed** for this lab. If it's disabled, not permitted, or you can't confirm, use the **PDF-only route** under the fallback below, including the fictional benchmark on page 5.
3. Download [Retail-Omnichannel-Briefing-Pack.pdf](Retail-Omnichannel-Briefing-Pack.pdf). Open it and confirm there are five pages.
4. **Stop screen sharing before the first Researcher run.** With sharing off, attach the PDF in a new conversation and run Task 1. In Task 2, read the full report and inspect every citation privately. Do not project the report until you have confirmed all its content comes only from the fictional PDF or permitted public web sources. If you see real work data or cannot confirm the source scope, stop immediately and switch to the offline manual fallback. Do not display or share that output.

## Scenario

Before **Mega Sale Week (1–7 December)**, Tailwind Traders needs to choose a design for **Tailwind Rewards** early access and pickup. You are preparing a recommendation for the Customer Experience Director. Compare the three options in the pack rather than treating any option as already approved.

## Task 1 - Request a full report and answer any clarifying question

```text
Prepare a complete cited decision report in English for the Tailwind Traders Customer Experience Director ahead of Mega Sale Week (1–7 December). Do not limit it to one page yet. Use only the attached Retail-Omnichannel-Briefing-Pack.pdf and public web sources if web search is enabled and allowed for this lab. Do not use Work sources, such as organizational Outlook, Teams, OneDrive or SharePoint content. If you need clarification, ask one focused question before writing.
If public web search is enabled and allowed, research both health and beauty omnichannel retail trends and retail loyalty trends, including member early access. Use public sources only for industry background, never to verify claims about the fictional Tailwind Traders.
Compare options A, B and C from page 4 against customer experience, store capacity and staffing, inventory exposure, coupon stacking and promotion cost. Lead with a recommendation and its rationale, then include an options table, three next actions, and open decisions. Distinguish evidence, recommendation and unresolved items.
Cite PDF claims inline by page and source ID. Separate pages 1–4 (fictional internal evidence) from page 5 (fictional external training benchmark). If you find relevant real public evidence, label it separately and cite the source title, URL and publication date if available. If no public web sources were used, say so; don't invent a web citation or present page 5 as real research.
```

Answer any clarifying question before asking for the full report. If Researcher asks how to weigh the decision, you can reply:

```text
Prioritize keeping pickup promises without overloading stores. Compare all three options, flag cost as pending Finance review, and do not assume any option or terms are approved. Please produce the full cited report now.
```

## Task 2 - Audit the full report and citations privately

With screen sharing still off, read the full report and inspect every citation to check that no content comes from outside the permitted sources. Open the PDF and match each ID to the page and claim. The report should cover these six labels, even if it puts the fictional benchmark notes in a separate section.

| Page | Label | What to check |
|---|---|---|
| 1 | `R-INT-01` | The 12-store spring pilot was about readiness, not proving which channel was best. |
| 2 | `R-INT-02` | S06 and S07 had the highest concentration of delayed pickups; the suggested measures are not approved policy. |
| 3 | `R-INT-03` | Two-hour pickup may be feasible for S01–S05; check the conditions cited for S06–S12. |
| 4 | `R-INT-04` | Compare the three actual options; eligibility, exclusions, capacity and cancellations are open. |
| 5 | `LAB-BENCH-01` | The 18% figure about missed promises is a fictional training example. |
| 5 | `LAB-BENCH-02` | The 22% figure about coupon escalations is a fictional training example. |

Open every public web citation used and check that it supports the claim. If you find real work data or cannot verify the source scope, stop and switch to the offline manual fallback without sharing the report. If the source scope is confirmed but a citation is missing or attached to the wrong claim, ask Researcher to fix it or remove the unsupported statement. Check the corrected report before continuing.

## Task 3 - Condense the verified report to one page

After the citation audit, send this follow-up in the same conversation. Do this for the PDF-only route too.

```text
Condense the corrected report to one page for the Customer Experience Director. Preserve the recommendation, the comparison of options A, B and C, the three next actions, open decisions, and the inline citations supporting the retained claims. Distinguish the PDF's fictional internal evidence (pages 1–4), its fictional external benchmark (page 5), and any real public web evidence already verified. Do not add sources or claims. If no public web evidence was used, say so.
```

Keep sharing off while you review the one-page brief and its citations. Only project it after confirming the source rules still hold; otherwise use the offline manual fallback.

## Expected result

A full cited report that passed the source audit, plus a one-page brief that preserves the recommendation, comparison of all three options, three practical actions, open decisions, and inline citations. One defensible recommendation is to assess a limited pilot rather than promise two-hour pickup across all 12 stores. The citations should separate internal lab evidence, fictional external benchmarks and any real public evidence.

## Boundaries

The PDF does not confirm actual capacity, approved terms or promotion cost. Keep those items open and send them to the appropriate owners. The optional personal workflow exercise is separate: in an authorized fictional training environment, start a new conversation and ask about your training account's last 90 days of Outlook, Teams or OneDrive activity. This is not needed to complete the lab; don't bring those sources into the briefing.

## Summary

Save the one-page brief only after verifying its sources. Identify one claim you verified and one decision you would refer to a human owner. A citation is useful only if it supports the specific claim.

## Note: If Researcher isn't available

- **PDF-only route (web search disabled or not allowed):** In Task 1, explicitly instruct Researcher to use only the attached PDF and not to search the web. Cite pages **1–4** as fictional internal evidence and page **5** as a **fictional external benchmark**; expressly note that no public web evidence was used. Audit the full report in Task 2, then use Task 3 to condense it to one page.
- **If Researcher is unavailable:** Try standard **Copilot Chat** under the same isolation and screen-sharing conditions. Attach the PDF or paste the relevant fictional passages with their page numbers and IDs, then follow Tasks 1–3.
- **Offline manual fallback (uncertain source scope, real work data, or neither tool usable):** Do not display or share the online output. Using only the PDF offline, have the instructor lead a comparison of options A–C, check a manually drafted report against the six source labels, then condense it to a one-page brief without losing the inline citations.
