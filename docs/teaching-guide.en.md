<!--
This file is an original trainer-preparation digest for teaching use. It is not official Microsoft courseware and is not a verbatim copy of the official trainer handbook, speaker notes, or assessment answers.
All external links should follow the "Links" and "Videos" sections in README.md, which have been individually verified.
The packages under DEMO/ are historical delivery examples for reference only, not official course content.
-->

# MS-4019 Teaching Preparation Guide (Trainer Use)

**English** \| [繁體中文](teaching-guide.md) \| [简体中文](teaching-guide.zh-cn.md)

> **MS-4019-A: Transform your everyday business processes with agents** — teaches business users to build, manage, share, and use agents in **Microsoft 365 Copilot Chat** and **SharePoint** without writing code.
> Audience: general business users (no coding required) | Level: Beginner | Duration: 1 day | Completion: **Achievement Code (no Applied Skills credential and no certification exam)**
> Content as of: 2026-07 (before every delivery, review the MCT Download Center **Change Log** for updates)
>
> ⚠️ **Product-version drift:** the course slides are approximately an early-2026 version, while Microsoft 365 Copilot and SharePoint agents change frequently. **Known changes:** since **June 2026**, SharePoint agents no longer require an approval workflow and now support **Lists and Site Pages (ASPX)** as knowledge sources. Before class, always use the current official documentation linked under `README.md` "Links" and verify the UI and features in a real tenant.

---

## 0. Course at a glance

- The full course has **one Learning Path** (with the same name as the course), containing **4 content modules** plus the introduction, review, and conclusion.
- **Only M2 and M3 have hands-on labs**; M1 and M4 use videos and discussion and have no standalone lab.
- The course uses **BYOS (Bring Your Own Subscription)**: learners complete the labs in their **own** Microsoft 365 Copilot subscription; there is no fictional tenant.
- The course slides contain **3 official short videos** (one each in M1, M3, and M4), each followed by a discussion slide.

| Module | Topic | Lab? | Embedded video | Suggested time |
|---|---|:---:|:---:|:---:|
| Introduction | Course, trainer, and learner introductions; audience and prerequisites | — | — | 30 min |
| **M1** | Get started with agents (what an agent is, access and licensing, benefits, IT governance) | No | Yes | 60 min |
| **M2** | Explore prebuilt agents (Analyst, Researcher, Prompt Coach, Idea Coach, Writing Coach) | 3 | — | 90 min |
| **M3** | Build and manage an agent (Agent Builder and SharePoint tools, testing and management) | 2 | Yes | 120 min |
| **M4** | Share and use agents (sharing, Teams, interaction) | No | Yes | 45 min |
| Review | Learning Path review discussion (slide section, not a Learn module) | — | — | 15 min |
| Conclusion | Recap, achievement redemption, next courses | — | — | 10 min |

> The time estimates above are for slide-based teaching and **do not include** time for Module Assessment questions in class. Adjust the pace to the learners' background.

---

## 1. Pre-class checklist

**Trainer preparation**
- [ ] Read every unit in all 4 Learn modules, paying special attention to items marked "new/changed" (compare the Change Log).
- [ ] **Complete all 5 official labs yourself** (M2 × 3 and M3 × 2) and record likely points of failure.
- [ ] Watch all 3 embedded videos and prepare 2–3 guided discussion questions for each.
- [ ] Review the Module Assessment questions and be able to explain why each answer is correct (learners may challenge them).

**Environment and accounts (remind learners)**
- [ ] Every learner needs working access to **Microsoft 365 Copilot** (BYOS).
- [ ] **Microsoft Edge** is recommended; the Copilot entry point is `https://m365.cloud.microsoft`.
- [ ] For the M3 SharePoint agent lab, a personal SharePoint site is best; **learners without a site can use the Fabrikam simulation provided by the course**.
- [ ] Reinforce data privacy: the Researcher and agent-choice labs use **the learner's own** Outlook, OneDrive, and Teams data. Do not use sensitive content.

**UI and regional drift (changes often)**
- The location of Agents in the Copilot navigation and the Agent Store category ("Built by Microsoft") may change by release. If the agent is not visible, try **All agents → Agent Store**.
- The Agent Builder **Describe** tab is not available in every region or language. If unavailable, use the **Configure** tab, which provides the complete functionality.
- Availability of prebuilt agents such as Analyst and Researcher depends on licensing and rollout. Check again the day before class.

---

## 2. Teaching focus by module

### M1 — Get started with agents (60 min)

**Core message:** an agent is an AI assistant embedded in Copilot Chat or SharePoint. Business users can build one themselves, but **data governance remains the organization's responsibility**.

**Required talking points**
- **Difference between the two entry points** (see §3 licensing reference): Copilot Chat (available broadly, web grounding, no additional charge) versus full Microsoft 365 Copilot (licensed access to work data and tenant Graph grounding).
- **Two ways for an agent to read work data:** assign a Microsoft 365 Copilot license, or enable **pay-as-you-go (Copilot Credits)** for Copilot Chat users.
- **SharePoint agent permissions:** **Edit** or higher is required to create; users with Read can only use an agent that has been shared with them; external users are site visitors by default.
- **Benefits** (use one or two examples): simplify routine work, improve search, enable collaboration and personalization, and support security and compliance monitoring.
- **IT governance:** policy, risk, access control, data management, and auditing. Emphasize that "users build agents; the organization sets the rules."

**Video (M1):** `Microsoft 365 Copilot | SharePoint agents` (listed in the README Videos table). After the video, use the discussion slide and ask: "Which scenario in the video is closest to your work?"

**Class interaction:** use the "Using agents in your organization" discussion slide. Ask learners to name one process they could automate (10–15 min; extend if discussion is active).

**Common questions**
- "Can the free version of Copilot Chat build agents?" → Yes, but it uses web grounding only. A license or PAYG is required to read company data.
- "Can an agent see a file that I cannot access?" → No. The agent always **inherits existing permissions**.

---

### M2 — Explore prebuilt agents (90 min, including 3 labs)

**Core message:** prebuilt agents are ready to use with no setup, and learners operate them through natural language. The module's central question is "**Which agent should I use for this job?**"

**Five-agent reference** (details in §4): Analyst (data analysis and Python execution), Researcher (deep research with citations and longer responses), Prompt Coach (prompt rewriting), Idea Coach (brainstorming), and Writing Coach (professional writing).

**Lab checkpoints and troubleshooting**

| Lab | Goal | Time | Common issue / response |
|---|---|:---:|---|
| L1 Analyst | Use Analyst to analyze the **Project Nexus survey** workbook | ~15–20 min | Download the official sample `.xlsx` first. Analyst may run several Python steps; ask learners to wait for the aggregate result. Long blank areas may appear between responses (known display issue; scroll up to find the result). |
| L2 Researcher | Use Researcher across Outlook, OneDrive, and Teams to synthesize **the learner's own** data | ~20 min | Complex queries take longer and responses can be 8–10 pages. **Tell learners to ask for a summary of the key points.** Use their own data and avoid sensitive content. |
| L3 Agent choice | Choose one non-Analyst/non-Researcher prebuilt agent for a real work problem from the last 90 days | ~15–20 min | Encourage learners to try several agents. The purpose is to show the range of available agents. |

**Custom Session 0 prebuilt-agent labs:** BYOS means learners use their own subscription and tenant to complete the labs. Analyst uses the official Project Nexus sample, while Researcher and the agent-choice lab connect to or bring in work data the learner can access. If the class has no Outlook, Teams, or OneDrive material that can be discussed openly, or if the class should use the same inputs to compare results, use either original industry track under `docs/`:

- **Retail (Tailwind Traders):** `docs/retail/session-0-*`. Five standalone labs cover Analyst, Researcher, Prompt Coach, Idea Coach, and Writing Coach. The scenarios extend the Session 1–2 world of 12 stores and Mega Sale Week, from 360 membership and pickup-survey records and an omnichannel readiness brief to shared Prompt Coach materials, a Platinum pre-sale, and store/member communication drafts.
- **Electronics Manufacturing (Tailwind Traders):** `docs/electronics-manufacturing/session-0-*`. Four FATP plants, five lines, 360 Q3 IQC/OTD audits, Peak Shipment ramp readiness, and the TW-C2/MY-P4 AOI and rapid-changeover proposal create an industry scenario separate from Retail.

**Pacing options:** according to the estimates on each page, all 5 standalone Session 0 labs require **110–150 minutes**. In the standard one-day course, M2 has **90 minutes**: roughly **25–35 minutes** for teaching and discussion and **55–65 minutes** for hands-on work. For a standard class, select **2 complete labs**, for example Analyst (20–30 min) plus Researcher (25–35 min), or one data-analysis/research lab plus one Coach lab. If a third Coach lab is required, use a shortened version (for example, Prompt Coach Tasks 1–3 only, skip Task 4, or Draft 1 only in Writing Coach), a trainer demonstration, or take-home work. Schedule all 5 labs only for an extended workshop or half-day session that can reserve **110–150 minutes of hands-on time**. Every page includes fallback steps, boundary tests, and explicit expected results.

> [!IMPORTANT]
> Even if a Researcher prompt says "use only the attached PDF and public sources," it still cannot guarantee that a production tenant will not include work data the user can access. For strict isolation, use a training tenant containing only fictional data, or turn off Work sources where the UI supports it. If web search is disabled by the administrator, use the fictional external benchmark excerpt in section 5 of the Researcher PDF as a fallback.

**Demonstration suggestion:** use `DEMO/20260515-Cathy/` (wealth management, compliance, and ESG scenarios) or `DEMO/20250909-MOMO/` to demonstrate Analyst or Researcher. **These are historical demonstration assets, not official course material; adapt them to the current tenant.**

---

### M3 — Build and manage an agent (120 min, including 2 labs)

**Core message:** learners can build an agent without code. The most important concept in this module is that **the two building tools have different capabilities**.

**Required talking points**
- **The two tools** (see §3 comparison): **Agent Builder** in Copilot Chat (the lightweight Copilot Studio experience) versus the **Copilot agent tool built into SharePoint**.
- **Two Agent Builder tabs:** **Describe** (conversational natural language; the system produces the instructions, but regional and language support vary) versus **Configure** (manual field-by-field configuration; most complete). The tabs stay in sync.
- **Agent components:** icon (`.png`, ≤1 MB), name, description, instructions, **capabilities (Code Interpreter and Image generator — available only in Agent Builder, not the SharePoint tool)**, knowledge sources, and suggested prompts.
- **SharePoint tool limitations:** three tabs (Overview, Sources, Behavior); no capabilities area; no template selection; and **it does not refine instructions conversationally like Agent Builder** (write the instructions completely the first time). No more than 3 suggested prompts.

**Video (M3):** `One-click AI Agents` (README Videos 03-02). On the discussion slide, ask: "Which capability is most appealing when you build a SharePoint agent?"

**Lab checkpoints and troubleshooting**

| Lab | Goal | Time | Common issue / response |
|---|---|:---:|---|
| L1 Copilot Chat agent | Use Agent Builder to build an agent about a topic **the learner is interested in** | ~25 min | There is no single correct answer. Encourage a custom topic and remind learners to **test it after building**. Then return to the instructions, knowledge sources, and suggested prompts to improve it. |
| L2 SharePoint agent | Build an agent with the SharePoint tool | ~25 min | **Learners without a SharePoint site use the Fabrikam simulation** (same steps). Emphasize that the instructions must be complete on the first pass. |

**Demonstration suggestion:** `DEMO/20260515-Cathy/場景六_AgentBuilder_Demo步驟.md` can be used as a complete Agent Builder demonstration script (historical material; complete it once before class).

---

### M4 — Share and use agents (45 min)

**Core message:** a completed agent can be shared, but **sharing an agent does not automatically share permissions to the underlying data**.

**Required talking points**
- **Three Copilot Chat sharing options:** anyone in the organization, specific users (prefer a **security group**), or only you (default).
- **SharePoint sharing (changed in June 2026):** **no approval workflow is required**. Site members with **Edit** permission can create, edit, and share an agent (`.agent` file); the site owner can designate the site's **primary agent**. (The slides still show the old "site owner/admin approval" flow; call out the change.)
- **Key concept:** recipients can only use knowledge sources **they have permission to access**. Sharing an agent **does not automatically change permissions**, so access to the underlying resources may need to be adjusted separately. Recipients **cannot edit** the agent, and an edited agent must be **shared again** before recipients see the latest version.
- **Teams:** bring the agent into a channel or group with the sharing link and interact with it through an **@mention**.
- **Interaction:** the agent answers only from content that is listed as a source and that **you can access**; a hub site can include its associated sites; chat history is **visible only to you** and can be renamed or deleted. (The slides say "Lists and Site Pages are not supported," but the **current product supports** Lists and Site Pages (ASPX) as sources. Follow the official documentation.)

**Video (M4):** `Leading engineering firm Amey keeps employees safer with SharePoint agents` (README Videos 04-02; the course slides present it as "A real-life use case of using agents in SharePoint"). Use the discussion slide afterward.

---

### Review + conclusion (25 min)

- Learning Path review (slide section, **not a Learn module**): quickly recap the key points from all four modules.
- Conclusion: remind learners to redeem the **Achievement**, complete the survey, and review the follow-on courses (see §7).

---

## 3. Licensing, access, and grounding reference

| Area | Microsoft 365 Copilot **Chat** (included/free) | Full **Microsoft 365 Copilot** (licensed) |
|---|---|---|
| Who can use it | Users with an eligible Microsoft 365 or Office 365 license | Users assigned a Copilot license |
| Grounding | **Web grounding** through public data via Bing | Adds **Work grounding** through the tenant's Microsoft Graph (SharePoint, OneDrive, Teams) |
| Build an agent | Yes (free web grounding only) | Yes (including access to work data) |
| Agent reading "work data" | Requires **pay-as-you-go (Copilot Credits)** | Included in the license; grounded responses **are not billed separately** |
| Best fit | Establish "AI usage" habits and get started | Full experience with deep organizational-data integration |

> Organizations can **mix both**: assign the full license to some people and use PAYG for others. Copilot Credits are consumed only for retrieval grounded in tenant data.

**SharePoint agent permission reference:** Edit or higher = can build and use; Read = can only use a shared agent; external users are visitors by default unless added as members or assigned a license.

---

## 4. When to use each prebuilt agent

| Agent | In one sentence | Best for | Trainer reminder |
|---|---|---|---|
| **Analyst** | Analyze and visualize your work data | Spreadsheet or report analysis, trends, charts | Can run Python (Code Interpreter), correlate multiple files, and respect permissions |
| **Researcher** | Deep research with citations | Find facts or trends across sources and synthesize long documents | Multi-step deep reasoning with source citations; responses can be long → ask for a key-point summary |
| **Prompt Coach** | Improve how a prompt is written | Prompt rewriting and troubleshooting | Good for learners new to Copilot |
| **Idea Coach** | A sounding board for ideas | Brainstorm and pressure-test proposals | Challenges and extends the idea rather than only agreeing |
| **Writing Coach** | Polish professional writing | Improve the clarity and tone of email, reports, or presentations | Can adapt style to the intended audience |

---

## 5. Relevant existing DEMO assets (historical examples, not official material)

| DEMO package | Content | Relevant modules |
|---|---|---|
| `DEMO/20260515-Cathy/` (Cathay Financial Holdings) | Six scenarios (long-term care product, wealth management, compliance risk, cross-subsidiary transformation, ESG, **AgentBuilder**) + Word/Excel/PPTX generators + full teaching flow | M2 (Analyst/Researcher scenarios), **M3 (scenario 6, AgentBuilder)** |
| `DEMO/20250909-MOMO/` (Momoshop) | Trainer PPTX, learner lab guide, minute-by-minute flow, sample reports | Combined M2 and M3 demonstration |
| `DEMO/Prompt Guides/` | Copilot prompt guides for Researcher, Analyst, Idea Coach, Writing/Career Coach, Word, Excel, and PowerPoint | M2 and M3 |

> Complete the material once before using it, and adjust it to the current tenant and UI. Do not present it as a standard answer.

---

## 6. Common questions and pitfalls (Q&A)

- **Q: What if a learner has no Copilot license?** BYOS is a prerequisite. Without a license, the learner cannot complete most labs; use trainer observation as the fallback.
- **Q: The Analyst or Researcher agent is missing. What now?** Go to All agents → Agent Store → "Built by Microsoft." Availability depends on licensing and rollout.
- **Q: The Describe tab is missing.** The region or language may not support it. Use the Configure tab, which is fully functional.
- **Q: Why can't someone see the data after the agent is shared?** Sharing an agent does not grant data permissions. Adjust sharing for the knowledge sources (files, folders, or sites) separately; use a security group.
- **Q: Why does someone still see the old version after I edit the agent?** Edits require **resharing**. When SharePoint files or folders are sources, share the agent again with the same group to keep access aligned.
- **Pitfall: Researcher responses are too long** and overwhelm learners → always teach them to ask for a summary.
- **Pitfall: The SharePoint tool does not converse** → write the instructions completely; do not expect refinement suggestions like Agent Builder provides.

---

## 7. Follow-on learning and later courses

- Suggested learning paths in the conclusion slides: **MS-4004** (Copilot use cases), **MS-4017** (manage and extend Copilot), and **MS-4018** (draft, analyze, and present with Copilot). (The slides also mention MS-4007 user adoption, but its Learn course page cannot currently be parsed, so it is not included in the README.)
- For authoritative links to concepts and services, always use the **`README.md` Links / Videos sections** (individually verified; official links only).
