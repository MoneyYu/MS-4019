---
layout: default
title: Session 0 - Idea Coach (English)
lang: en
---

# Session 0 - Idea Coach (English)

**English** \| [繁體中文](../zh-tw/index.md) \| [简体中文](../zh-cn/index.md)

[← Back to Electronics Manufacturing Labs](../../index.md)

## About this lab

Use **Idea Coach** to stress-test a two-plant pilot and make the decision clearer for two different audiences. Allow **20–25 minutes**. There is no download.

> Tailwind Traders and this pilot proposal are fictional and for training only. Do not paste real line, supplier or financial information. See the [electronics manufacturing scenario](../../index.md).

## Before you start

Open [Microsoft 365 Copilot](https://m365.cloud.microsoft). Try **Agents** in the left navigation. If it is missing, look under **More/All agents → Built by Microsoft**. Find **Idea Coach** and add it first if offered. Menu names and availability vary by tenant and rollout.

## Scenario

An Operations team is proposing automated optical inspection (AOI) alongside a faster night-shift changeover. Leadership has not approved the idea. Copy this proposal into the conversation as the common source for all tasks.

```text
Fictional pilot proposal — Tailwind Traders Electronics Manufacturing
During line-change readiness on 12–14 October, pilot AOI plus a faster night-shift changeover at TW-C2 Hsinchu on L2-NET (5G & Networking) and MY-P4 Penang on L5-EDG (Edge & IoT Devices). Keep the scope to one line per plant. Peak Shipment Week is 15–21 October.
Start with non-customer test lots and retain the existing inspection and release process. Compare changeover time, downtime, AOI false rejects and operator training load against each line's baseline. The baseline values, sample sizes, thresholds and budget are not yet agreed.
Propose a named night-shift owner per plant and a 20:00 local stop/go review. Have Quality Engineering and the plant managers review the measured results and rollback plan before any expansion. Nothing in this proposal authorizes a rollout or the release of customer lots.
```

## Task 1 - Test the case for the pilot

```text
Using only the pasted pilot proposal, identify two strengths and two gaps, then prepare a compact SWOT (strengths, weaknesses, opportunities, threats). Label what the proposal actually states, what you are assuming, and what you recommend. Give the strongest objection a night-shift supervisor, Quality Engineering and Finance might each raise. For each objection, identify evidence that would help answer it; don't invent that evidence.
```

## Task 2 - Turn risks into stop/go questions

```text
Draft a pilot risk table with these columns: risk, measurement, review owner or proposed role, evidence needed, proposed stop/go condition, and rollback action. Cover downtime, false reject rate, night-shift training load and the 20:00 local stop/go review. Define a false reject as a flagged unit later confirmed good by the reference inspection. Explain what data would establish its rate. Do not invent numeric thresholds. Make clear what happens if the baseline, training sign-off or approval is missing. Compare holding the pilot with running only the bounded test.
```

## Task 3 - Reframe the same proposal

```text
Write two short pitches for the same two-line pilot, without changing its scope. For Plant Managers, focus on staffing, downtime, inspection and rollback. For VP Operations/Finance, focus on shipment exposure, capacity, budget evidence and the decision requested; don't invent ROI, quotations or savings. End each pitch with one concrete decision to ask for and what evidence is still needed. Mark each ask as proposed, not approved.
```

## Expected result

- The SWOT and objections surface uncertainties instead of treating proposed benefits as measured results.
- The risk table says who would review downtime, false rejects and training evidence at the proposed gate. If evidence or sign-off is missing, the pilot stays in test/hold status rather than switching to normal production.
- The two pitches ask for different decisions but keep the same sites, lines, dates and inspection safeguards.

## Boundaries

Idea Coach can pressure-test reasoning; it cannot validate actual yield, supplier quotations, MES data or regulations. Engineering and Quality validate baselines, sample sizes, thresholds and release criteria. Plant Managers own staffing and operational go/no-go, and VP Operations/Finance decides on funding and scale. The exercise makes no real decision.

## Summary

A useful proposal tells reviewers not only why to try the pilot but what evidence would make them hold, stop or proceed.

## Note: If Idea Coach isn't available

Use standard Copilot Chat as a skeptical proposal reviewer, or try the [official Idea Coach template in Agent Builder](https://learn.microsoft.com/plugins/agent-template-idea-coach) if available. If neither route works, have the instructor assign the Plant Manager, Quality Engineering and Finance roles. Compare objections, gates and audience-specific asks using the same proposal.
