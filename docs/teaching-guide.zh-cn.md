<!--
本文件为讲师备课使用的“原创整理”，并非 Microsoft 官方教材，也非逐字转载官方讲师手册、演讲者备注或测验答案。
所有外部链接请以 README.md 的“Links”与“Videos”为准（已逐项验证）。
DEMO/ 内的打包内容属于历史交付示例，仅供演示参考，并非官方课程内容。
-->

# MS-4019 备课指南（讲师用）

[English](teaching-guide.en.md) \| [繁體中文](teaching-guide.md) \| **简体中文**

> **MS-4019-A：Transform your everyday business processes with agents** — 教业务用户以**无代码**方式，在 **Microsoft 365 Copilot Chat** 与 **SharePoint** 中建立、管理、分享与使用 agent。
> 对象：一般业务用户（无需编写代码）｜等级：Beginner｜时长：1 天｜完训：**Achievement Code（无 Applied Skills 凭证、无认证考试）**
> 内容 as-of：2026-07（每次开课前请对照 MCT Download Center 的 **Change Log** 复查是否改版）
>
> ⚠️ **产品版本落差提醒**：本课投影片约为 2026 年初版本，而 Microsoft 365 Copilot／SharePoint agent 更新频繁。**已知变更**：自 **2026/6 起，SharePoint agent 不再需要审批流程**，且**已支持将 Lists 与 Site Pages（ASPX）纳入知识来源**。授课前请一律以 README“Links”中的**当前官方文档**为准，并实机确认 UI 与功能。

---

## 0. 课程速览

- 全课只有**一条 Learning Path**（与课程名称相同），底下有 **4 个内容模块** + 课程导论／复习／结论。
- **只有 M2、M3 有动手 Lab**；M1、M4 以视频与讨论为主，没有独立 Lab。
- 采用 **BYOS（Bring Your Own Subscription）**：学员使用**自己的** Microsoft 365 Copilot 订阅完成 Lab，没有虚构租户。
- 课程投影片内置 **3 段官方短视频**（M1、M3、M4 各一段），每段后面都接一张讨论投影片。

| 模块 | 主题 | 有无 Lab | 内置视频 | 建议时间 |
|---|---|:---:|:---:|:---:|
| 导论 | 课程／讲师／学员介绍、对象与先决条件 | — | — | 30 分钟 |
| **M1** | Get started with agents（agent 是什么、访问与许可证、效益、IT 治理） | 无 | 有 | 60 分钟 |
| **M2** | Explore prebuilt agents（Analyst／Researcher／Prompt Coach／Idea Coach／Writing Coach） | 3 个 | — | 90 分钟 |
| **M3** | Build and manage an agent（Agent Builder 与 SharePoint 工具、测试／管理） | 2 个 | 有 | 120 分钟 |
| **M4** | Share and use agents（分享、Teams、交互） | 无 | 有 | 45 分钟 |
| 复习 | Learning Path 复习讨论（投影片段落，并非 Learn 模块） | — | — | 15 分钟 |
| 结论 | 回顾、成就兑换、后续课程 | — | — | 10 分钟 |

> 以上为投影片讲授时间的估算，**不包含**课堂进行 Module Assessment 题目的时间；请按学员背景灵活调整。

---

## 1. 开课前检查清单（Pre-class）

**讲师自身准备**
- [ ] 读完 4 个 Learn 模块的全部单元，尤其留意“新增／变更”项（对照 Change Log）。
- [ ] **亲自跑完全部 5 个 Lab**（M2×3、M3×2），记录容易卡住的地方。
- [ ] 看完 3 段内置视频，为每段准备 2–3 个引导讨论问题。
- [ ] 检查 Module Assessment 题目，能够说明为什么某个答案正确（学员可能提出质疑）。

**环境与帐户（提醒学员）**
- [ ] 每位学员都需要可用的 **Microsoft 365 Copilot** 访问权限（BYOS）。
- [ ] 建议使用 **Microsoft Edge**；Copilot 入口为 `https://m365.cloud.microsoft`。
- [ ] M3 SharePoint agent Lab：最好有自己的 SharePoint 站点；**没有站点者可使用课程提供的 Fabrikam 模拟环境**。
- [ ] 提醒数据隐私：Researcher／Agent choice Lab 会使用**学员自己的** Outlook／OneDrive／Teams 数据，请勿使用敏感内容。

**UI／地区漂移提醒（变动很频繁）**
- Agent 在 Copilot 导航中的位置、Agent Store 分类（“Built by Microsoft”）可能随版本调整；找不到时走 **All agents → Agent Store**。
- Agent Builder 的 **Describe** 选项卡并非所有地区／语言都支持；不支持时改用功能完整的 **Configure** 选项卡。
- prebuilt agent（例如 Analyst／Researcher）的可用性取决于许可证与推出进度，请在开课前一天再次确认。

---

## 2. 逐模块教学重点

### M1 — Get started with agents（60 分钟）

**核心信息**：agent 是嵌入 Copilot Chat／SharePoint 的 AI 助手；业务用户可以自己建立，但**数据治理是组织的责任**。

**必讲谈话点**
- **两种入口的差异**（见 §3 许可证速查）：Copilot Chat（广泛可用、Web grounding、无额外费用）与完整 Microsoft 365 Copilot（需许可证、可访问工作数据／tenant Graph grounding）。
- **让 agent 读取“工作数据”的两条路径**：分配 M365 Copilot 许可证，或为 Copilot Chat 用户启用**按用量付费（Copilot Credits）**。
- **SharePoint agent 权限**：需要 **Edit 以上**权限才能“建立”；只有 Read 权限的用户只能使用已分享的 agent；外部用户默认视为 site visitor。
- **效益**（用一两个例子即可）：简化例行工作、改善搜索、协作、个性化、安全／合规监控。
- **IT 治理**：政策、风险、访问控制、数据管理、审计。强调“用户建立 agent，组织制定规则”。

**视频（M1）**：`Microsoft 365 Copilot | SharePoint agents`（README Videos 表格）。播放后接讨论投影片，询问学员：“这段视频中哪个场景最接近你们的工作？”

**课堂互动**：使用“Using agents in your organization”讨论投影片，让每位学员举出一个可以自动化的流程（10–15 分钟；讨论热烈时可延长）。

**常见提问**
- “Copilot Chat 免费版能建立 agent 吗？”→ 可以，但只使用 Web grounding；要读取公司数据需许可证或 PAYG。
- “agent 会看到我没有权限的文件吗？”→ 不会，agent 一律**沿用既有权限**。

---

### M2 — Explore prebuilt agents（90 分钟，含 3 个 Lab）

**核心信息**：prebuilt agent 开箱即用、无需设置，可通过自然语言操作。本模块重点在于“**什么时候使用哪一个**”。

**五个 agent 速查**（详见 §4）：Analyst（数据分析、可运行 Python）、Researcher（深度研究、附带引用、回复较长）、Prompt Coach（改写提示词）、Idea Coach（头脑风暴）、Writing Coach（专业写作）。

**Lab 检查点与疑难排解**

| Lab | 目标 | 时间 | 常见卡点／处理方式 |
|---|---|:---:|---|
| L1 Analyst | 使用 Analyst 分析 **Project Nexus 问卷**工作簿 | ~15–20 分钟 | 先下载官方示例 xlsx；Analyst 会运行**多个 Python 步骤**，请学员耐心等待聚合结果；回复中可能出现大片空白（已知显示问题，向上滚动即可看到结果）。 |
| L2 Researcher | 使用 Researcher 跨 Outlook／OneDrive／Teams 汇总**学员自己的**数据 | ~20 分钟 | 复杂查询**耗时较长**，回复常达 8–10 页 → **提醒学员追问“请摘要重点”**。使用自己的数据，避免敏感内容。 |
| L3 Agent choice | 自选一个（非 Analyst／Researcher）prebuilt agent，解决近 90 天的实际工作问题 | ~15–20 分钟 | 鼓励多尝试几个 agent；此 Lab 的目的在于让学员看到 agent 的广度。 |

**自定义 Session 0 Prebuilt Agent Labs**：BYOS 是指学员使用自己的订阅与租户完成 Lab；其中 Analyst 使用官方提供的 Project Nexus 示例，Researcher 与 Agent choice 则会连接或带入学员可访问的工作数据。如果班级没有可以公开讨论的 Outlook／Teams／OneDrive 素材，或希望全班使用同一组输入以验证结果，可改用 `docs/` 中两条原创行业轨道：

- **Retail（Tailwind Traders）**：`docs/retail/session-0-*`。5 个独立 Lab 对应 Analyst、Researcher、Prompt Coach、Idea Coach、Writing Coach；从 360 条会员／取货问卷、Mega Sale 全渠道简报、Prompt Coach 的 S06／S07 共用素材，到白金会员抢先购与门店／会员沟通草稿，全部延续 Session 1–2 的 12 家门店与 Mega Sale 世界观。
- **Electronics Manufacturing（Tailwind Traders）**：`docs/electronics-manufacturing/session-0-*`。以 4 座 FATP 工厂、5 条产线、360 条 Q3 IQC／OTD 审核、Peak Shipment 量产筹备与 TW-C2／MY-P4 AOI 快速换线提案，构建与零售完全分离的行业场景。

**教学节奏选择**：依据各页估计，完成全部 5 个独立 Session 0 Lab 需要 **110–150 分钟**。标准一日课程的 M2 共 **90 分钟**，其中讲授与讨论约 **25–35 分钟**，实作约 **55–65 分钟**。标准班安排 **2 个完整 Lab**，例如 Analyst（20–30 分钟）搭配 Researcher（25–35 分钟），或选择一个数据分析／研究 Lab 加一个 Coach Lab。若要加入第 3 个 Coach Lab，可只做精简版（例如 Prompt Coach 只做 Task 1–3，略过 Task 4；或 Writing Coach 只做 Draft 1），也可改为讲师演示或课后作业。只有延长工作坊或半日场能保留 **110–150 分钟实作时间**时，才安排完整做完 5 个 Lab。每页都包含 fallback、边界测试与明确预期结果。

> [!IMPORTANT]
> 即使 Researcher 提示词限定“只使用所附 PDF 与公开来源”，仍无法保证生产租户不会带入用户可访问的工作数据。如果课堂需要严格隔离，请改用仅包含虚构数据的训练租户，或在 UI 支持时关闭 Work sources。如果管理员禁用网络搜索，请使用 Researcher PDF 第 5 节的虚构外部基准摘录作为备用方案。

**演示建议**：可搭配 `DEMO/20260515-Cathy/`（财富管理、法遵、ESG 场景）或 `DEMO/20250909-MOMO/` 的示例文件演示 Analyst／Researcher（**这些都是历史演示素材，并非官方教材；请按当前租户调整**）。

---

### M3 — Build and manage an agent（120 分钟，含 2 个 Lab）

**核心信息**：无需编写代码即可建立 agent；**两种建立工具的能力不同**，这是本模块最重要的概念。

**必讲谈话点**
- **两种工具**（见 §3 对比）：Copilot Chat 内的 **Agent Builder**（轻量版 Copilot Studio）与 **SharePoint 内置的 Copilot agent 工具**。
- **Agent Builder 的两个选项卡**：**Describe**（通过对话式自然语言生成指令；受地区／语言限制）与 **Configure**（逐字段手动设置，功能最完整）。两者同步。
- **agent 组件**：图标（.png，≤1 MB）、名称、描述、指令、**能力（Code Interpreter／Image generator — 只有 Agent Builder 有，SharePoint 工具没有）**、知识来源与建议提示词。
- **SharePoint 工具限制**：三个选项卡（Overview／Sources／Behavior）、无“能力”区域、不能套用模板、**不会像 Agent Builder 一样通过对话帮你调整**（必须一次把指令写清楚），建议提示词最多 3 个。

**视频（M3）**：`One-click AI Agents`（README Videos 03-02）。播放后使用讨论投影片询问：“建立 SharePoint agent 时，哪个功能最吸引你？”

**Lab 检查点与疑难排解**

| Lab | 目标 | 时间 | 常见卡点／处理方式 |
|---|---|:---:|---|
| L1 Copilot Chat agent | 使用 Agent Builder 建立一个**学员感兴趣**的 agent | ~25 分钟 | 没有标准答案，鼓励学员自选主题；提醒**建立后要测试**，再返回调整指令／知识来源／建议提示词。 |
| L2 SharePoint agent | 使用 SharePoint 工具建立 agent | ~25 分钟 | **没有 SharePoint 站点者使用 Fabrikam 模拟环境**（步骤相同）；强调指令必须一次写完整。 |

**演示建议**：`DEMO/20260515-Cathy/场景六_AgentBuilder_Demo步骤.md` 可作为 Agent Builder 的完整演示脚本（历史素材，请先自行走过一次）。

---

### M4 — Share and use agents（45 分钟）

**核心信息**：建立的 agent 可以分享给更多人，但**分享 agent 不等于自动分享底层数据权限**。

**必讲谈话点**
- **Copilot Chat 分享三选项**：组织内任何人／指定用户（建议使用**安全组**）／仅自己（默认）。
- **SharePoint 分享（注意：2026/6 起已变更）**：**不再需要审批流程**；拥有 **Edit** 权限的站点成员均可建立／编辑／分享 agent（`.agent` 文件），站点所有者可以将某个 agent 指定为站点的**主要 agent**。（投影片仍展示旧的“站点所有者／管理员审批”流程，授课时要说明变更。）
- **关键概念**：被分享者只能使用**自己有权限**访问的知识来源；分享 agent 时**权限不会自动调整**，可能需要另行调整底层资源的分享设置。被分享者**不能编辑** agent；agent 编辑后必须**重新分享**，对方才能看到最新版本。
- **Teams**：使用分享链接将 agent 带入组／频道，通过 **@提及**进行交互。
- **交互重点**：agent 只使用**你有权限且被列为来源**的内容回答；hub site 可以关联其关联站点；聊天记录**仅自己可见**，可以重命名／删除。（投影片仍称“不支持 Lists／Site Pages”，但**当前产品已支持**将 Lists 与 Site Pages（ASPX）作为来源，请以官方文档为准。）

**视频（M4）**：`Leading engineering firm Amey keeps employees safer with SharePoint agents`（README Videos 04-02；课程投影片命名为“A real-life use case of using agents in SharePoint”）。播放后接讨论投影片。

---

### 复习 + 结论（25 分钟）

- Learning Path 复习（投影片段落，**并非 Learn 模块**）：快速回顾四个模块的重点。
- 结论：提醒兑换 **Achievement**、填写问卷、介绍后续课程（见 §7）。

---

## 3. 许可证／访问／grounding 速查

| 维度 | Microsoft 365 Copilot **Chat**（内置／免费） | **完整** Microsoft 365 Copilot（需许可证） |
|---|---|---|
| 谁能使用 | 拥有合格 M365／O365 许可证的用户 | 已分配 Copilot 许可证的用户 |
| grounding | 通过 Bing 使用公开数据的 **Web grounding** | 额外提供 **Work grounding**（tenant Microsoft Graph：SharePoint／OneDrive／Teams） |
| 建立 agent | 可以（仅限免费的 Web grounding） | 可以（包括访问工作数据） |
| 读取“工作数据”的 agent | 需要**按用量付费（Copilot Credits）** | 许可证已包含；grounded 回复**不另行计费** |
| 适用场景 | 建立“使用 AI 的习惯”、入门 | 深度集成组织数据的完整体验 |

> 组织可以**混合使用**：部分人员分配完整许可证，其他人使用 PAYG；Copilot Credits 只在对租户数据进行 grounding 检索时消耗。

**SharePoint agent 权限速查**：Edit 及以上＝可建立也可使用；Read＝只能使用已分享的 agent；外部用户默认是 visitor（除非被加入 member 或分配许可证）。

---

## 4. Prebuilt agents “何时使用哪个”

| Agent | 一句话说明 | 最适用 | 讲师提醒 |
|---|---|---|---|
| **Analyst** | 分析并可视化工作数据 | 电子表格／报表分析、找趋势、生成图表 | 支持运行 Python 代码（Code Interpreter）、可跨文件关联、遵循权限 |
| **Researcher** | 深度、有引用的研究汇总 | 跨来源查找事实／趋势、汇总长文档 | 多步深度推理并附来源引用；回复可能很长 → 追问“摘要重点” |
| **Prompt Coach** | 帮你把提示词写得更好 | 提示词改写、疑难排解 | 适合刚开始使用 Copilot 的学员 |
| **Idea Coach** | 充当想法的 sounding board | 头脑风暴、压力测试提案 | 会挑战并扩展你的想法，不只是认同 |
| **Writing Coach** | 润色专业写作 | 改善电子邮件／报告／演示文稿的清晰度与语气 | 可根据受众调整风格 |

---

## 5. 对应现有 DEMO 素材（均为历史交付示例，非官方教材）

| DEMO 包 | 内容 | 可对应模块 |
|---|---|---|
| `DEMO/20260515-Cathy/`（国泰金控） | 六大场景（长期护理产品、财富管理、法遵风险、跨子公司转型、ESG、**AgentBuilder**）+ Word／Excel／PPTX 生成器 + 完整授课流程 | M2（Analyst／Researcher 场景）、**M3（场景六 AgentBuilder）** |
| `DEMO/20250909-MOMO/`（Momoshop） | 讲师版 PPTX、学员 Lab 指南、逐分钟流程、示例报表 | M2、M3 综合演示 |
| `DEMO/Prompt Guides/` | Researcher、Analyst、Idea Coach、Writing／Career Coach、Word／Excel／PPT 的 Copilot 提示指南 | M2、M3 |

> 使用前请自行走过一次，并根据当前租户与 UI 调整；请勿当作标准答案照本宣科。

---

## 6. 常见问题与踩坑（Q&A）

- **Q：学员没有 Copilot 许可证怎么办？** BYOS 是本课前提；没有许可证的学员无法完成多数 Lab，可改为观看讲师演示。
- **Q：找不到 Analyst／Researcher agent？** 走 All agents → Agent Store → “Built by Microsoft”；部分 agent 的可用性取决于许可证／推出进度。
- **Q：Describe 选项卡不见了？** 当前地区／语言可能不支持，改用功能完整的 Configure 选项卡。
- **Q：分享 agent 后对方看不到数据？** 分享 agent 不会自动授予数据权限；需要另行调整知识来源（文件／文件夹／站点）的分享设置，建议使用安全组。
- **Q：修改 agent 后对方仍看到旧版本？** 编辑后需要**重新分享**；当 SharePoint 文件／文件夹作为来源时，应重新分享给同一组以保持一致。
- **踩坑：Researcher 回复太长**导致学员信息过载 → 一律教“请追问摘要”。
- **踩坑：SharePoint 工具不会对话** → 指令必须一次写完整，不要期待它像 Agent Builder 一样主动建议。

---

## 7. 延伸与后续课程

- 后续学习路径（结论投影片建议）：**MS-4004**（Copilot 使用场景）、**MS-4017**（管理与扩展 Copilot）、**MS-4018**（使用 Copilot 起草／分析／演示）。（投影片另提及 MS-4007 用户采用，但其 Learn 课程页当前无法解析，因此 README 未收录。）
- 概念与服务的权威参考链接一律以 **`README.md` 的 Links / Videos 部分**为准（已逐项验证、仅收录官方链接）。
