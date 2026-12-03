---
layout: default
title: Session 0 - Researcher (English)
lang: en
---

# Session 0 - Researcher (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

Use **Researcher** in Microsoft 365 Copilot to turn a five-page briefing pack into a cited ramp-readiness report, then edit it down to one page. Allow **25–35 minutes**.

> Tailwind Traders, its plants and the data in the PDF are fictional and for training only. Do not attach real company data. See the [electronics manufacturing scenario](../../index.md).

## Before you start

1. Download [Manufacturing-Ramp-Briefing-Pack.pdf](Manufacturing-Ramp-Briefing-Pack.pdf).
2. Open [Microsoft 365 Copilot](https://m365.cloud.microsoft). Try **Agents** in the left navigation. If it is missing, look under **More/All agents → Built by Microsoft**. Depending on the rollout, Researcher may also appear under Home **+ → Insights**. Menu names and features vary by tenant and rollout.
3. Determine whether public web search is enabled and allowed for the lab. For strict isolation, use a training tenant that contains only fictional data or disable **Work** sources if your tenant allows it. A prompt asking for particular sources is **not** a data isolation control. If you cannot establish the required isolation, use the offline fallback rather than running the exercise against real work content.
4. **Stop screen sharing and pause any live projection before the first Researcher run.** With sharing off, review the full report and open every citation privately. Do not share or project the result until you confirm that the report and its citations use only the fictional training PDF and, if enabled and allowed, public web sources. If you cannot confirm the source scope, do not show the result; immediately switch to the instructor-led offline PDF comparison.

## Scenario

The VP of Operations needs to decide what to escalate before the 12–14 October line-change and readiness window and **Peak Shipment Week (15–21 October)**. The briefing covers the four FATP plants, including coating variation at `L2-NET` and delivery recovery at `L4-AUT`. The VP needs to see which risks come from the internal briefing and which ideas are only external context.

## Task 1 - Set the source rules and answer clarifying questions

Attach the PDF in a fresh Researcher conversation. Send the prompt below, then answer the questions. For example, specify that the audience is the VP of Operations, that the report should cover all four plants and that no new pass/fail thresholds are approved.

```text
I'm preparing a Tailwind Traders ramp-readiness report for a fictional training exercise. Use only the attached Manufacturing-Ramp-Briefing-Pack.pdf and public web sources if public web search is enabled and permitted. Do not use Work sources, including email, chats, SharePoint and other files. Confirm the source scope and ask me up to three clarifying questions about the audience, decision and level of detail before drafting the report.
```

## Task 2 - Request the report

If web search is disabled or not allowed, add the first instruction below before sending the report prompt. That route is sufficient to complete the lab.

```text
Web search is off for this exercise. Compare the internal evidence on pages 1–4 with the fictional external EMS benchmark on page 5. Label page 5 as fictional training material, not as public research or actual performance evidence.
```

```text
Write a cited ramp-readiness report with: a recommendation, a plant or line risk table, trade-offs among options A–C, and next actions with proposed owners, missing evidence and decisions still needed. Use the 12–14 October readiness window and 15–21 October Peak Shipment Week. Cite internal claims with the PDF page and M-INT source label. If public web search is enabled and allowed, use generic manufacturing terms to find public sources for all three topics: global EMS dual-sourcing and second-source strategies; AI server assembly and thermal-management trends; and automotive-electronics quality-standard trends. Cite public sources separately by title, publisher and URL. Use them only as industry context, not to verify the fictional Tailwind Traders. If there is no usable web source, compare pages 1–4 with page 5. Label any use of LAB-BENCH-M01 and LAB-BENCH-M02 as fictional. Separate evidence, assumptions and proposed decisions; don't fill gaps with invented data.
```

## Task 3 - Audit the citations and condense to one page

Open the PDF and check that each claim matches its source and page. Open any public URLs and verify that they support the specific claim. Correct unsupported or mislabeled statements before sending the follow-up.

```text
Condense the corrected report to one page for the VP of Operations. Keep the decision needed, top three risks, action owners or owner roles, and the most important open evidence gaps. Keep the citations beside the claims and distinguish internal training evidence, the fictional appendix and any real public web context.
```

## Expected result

| What to verify | Source in the PDF |
|---|---|
| Executive brief: `L2-NET` VanguardOptics, `L4-AUT` NovaCap and the 12–14 October window | p. 1 · `M-INT-01` |
| Four-plant readiness, named night-shift owners and the 20:00 go/no-go check | p. 2 · `M-INT-02` |
| Quarantine and 8D for coating variation; a recovery plan, not a new customer promise, for NovaCap | p. 3 · `M-INT-03` |
| Options A–C and the decision criteria, including false rejects and downtime for option C | p. 4 · `M-INT-04` |
| **Fictional** EMS examples: 17% fewer peak-week line restarts (`LAB-BENCH-M01`) and 31% less status-meeting time (`LAB-BENCH-M02`) | p. 5 · fictional external benchmark excerpt |

The final page should distinguish observed risks from proposed actions. In the PDF-only route, use page 5 to discuss possible practices (written stop/go gates and shared PPM/OTD definitions), not to predict Tailwind Traders' results.

## Boundaries

This is a fictional briefing, not a source of live MES or ERP records, qualification evidence, regulatory conclusions or customer approvals. A sourced report does not authorize a changeover or supplier qualification. The lab needs no other data. A bring-your-own-scenario (BYOS) exercise with 90 days of engineering-project data is optional and separate; use only approved synthetic or properly de-identified material in an authorized environment.

## Summary

Check what the agent used before trusting what it wrote. A one-page recommendation is only as useful as the evidence it preserves and the uncertainty it makes visible.

## Note: If Researcher isn't available

If Researcher is missing, try the same steps in standard Copilot Chat if it can read the PDF and the required source isolation is in place. If web search is unavailable, compare pages 1–4 against the **fictional** page 5. If neither agent experience is available or isolation cannot be confirmed, have the instructor lead that comparison in the PDF and draft a one-page brief together.
