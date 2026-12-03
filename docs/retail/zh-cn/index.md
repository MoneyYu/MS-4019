---
title: 使用 Microsoft 365 Copilot 建立自己的智能体
lang: zh-Hans
---

# 使用 Microsoft 365 Copilot 建立自己的智能体

[English](../index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 MS-4019 实作 Lab 首页](../../zh-cn/index.md)

欢迎！在这组实作 Lab 中，你会为虚构的健康与美容零售商 Tailwind Traders 建立 AI 智能体。

> [!NOTE]
> 本 Retail 轨道的 Session 1 与 Session 2 内容复制自 [kristenchan/Agent-Retail](https://github.com/kristenchan/Agent-Retail) 的 commit [`8ff3780634b7e776f39360eb6f8904806a47b842`](https://github.com/kristenchan/Agent-Retail/commit/8ff3780634b7e776f39360eb6f8904806a47b842)。本 repo 已取得原作者授权；内部 Markdown 链接已针对 GitHub 与未来 Jekyll 网站进行调整，原始 Session 1 与 Session 2 二进制教材逐字节保持不变。
>
> **Session 0 - Prebuilt Agents** 是本 repo 为 MS-4019 M02 学习目标新增的原创扩展内容。它采用独立的 Retail 场景与新生成的资产，不会取代或修改上方已获授权的 Session 1 与 Session 2。

- **Session 0 - Prebuilt Agents：**使用虚构的 Tailwind Traders Retail 任务练习 Analyst、Researcher、Prompt Coach、Idea Coach 与 Writing Coach。
- **Session 1 - Agent Builder：**无需编写代码，即可建立可回答问题、分析数据，并可通过 skill 扩展的智能体。
- **Session 2 - Copilot Studio：**建立能收集信息、应用规则并执行操作的流程型智能体。

## 开始前准备

| 你需要 | Session 0 | Session 1 | Session 2 |
|---|---|---|---|
| 可访问 Microsoft 365 Copilot Chat 的工作帐户 | ✅ | ✅ | ✅ |
| 可使用 Lab 所需的预建智能体（可用性取决于许可证、功能推出进度和管理员策略） | ✅ | – | – |
| 可使用 Microsoft 365 Copilot 中的 **Agent Builder** | – | ✅ | – |
| 可使用 **Copilot Studio**，且能在可建立内容的环境中工作（例如开发人员环境） | – | – | ✅ |
| 下载各 Lab 页面列出的虚构文件 | ✅ | ✅ | ✅ |
| 内置 **Analyst** 智能体（需要 Microsoft 365 Copilot 许可证） | Analyst Lab | 可选 | – |
| Outlook 邮箱（仅可选的电子邮件步骤需要） | – | – | 可选 |

---

## Lab 场景

Tailwind Traders 同时经营实体门店与线上商店。在每年 **Mega Sale Week（12 月 1–7 日）**期间，人力资源、门店运营、采买与商品企划、市场营销、客户服务与财务团队都需要更快取得答案并保持一致执行。

### 关于 Tailwind Traders

Tailwind Traders 是一家经营实体门店和线上商店的健康与美容零售商，商品涵盖护肤、美妆、个人护理、健康与保健产品以及自有品牌系列。

顾客可在线上或门店购物，其中许多人也是 Tailwind Rewards 会员。

每次门店购物体验背后，都有多个团队共同协作：

| 团队 | 工作内容 |
|---|---|
| Store Operations（门店运营） | 管理日常门店作业：陈列、结账、库存与现场客户服务 |
| Trading & Merchandising（采买与商品企划） | 选品、规划库存并与供应商设计促销 |
| Marketing（市场营销） | 规划活动、社交媒体与会员沟通 |
| Customer Service（客户服务） | 回答各渠道的客户问题与投诉 |
| HR（人力资源） | 处理人员配置、休假、福利与培训 |
| Finance（财务） | 跟踪销售、毛利与促销成效 |

### 活动：Mega Sale Week

每年 12 月 1–7 日，Tailwind Traders 都会举办为期 7 天的全店特卖 **Mega Sale Week**（虚构）。活动包含全店折扣、Tailwind Rewards 双倍积分与限量套装。这些 Lab 可在任何时间完成：日期每年重复，没有 Lab 依赖特定年份。

对公司而言，这是一年最忙的时段。所有团队必须同时投入，而且每个人都有问题：

- **Store Operations：**“陈列必须在什么时候前完成？”
- **Trading & Merchandising：**“哪些商品不适用折扣？”
- **Marketing、Customer Service：**“会员能在特价上再使用电子优惠券吗？”
- **Finance：**“第一天的销售表现如何？”
- **所有人：**“我能在特卖期间休年假吗？”

这让 Mega Sale Week 成为观察 AI 智能体如何协助工作的理想场景。

> [!IMPORTANT]
> **Tailwind Traders** 是本 Lab 使用的模拟公司。所有政策、人员、数字与数据均为虚构，仅供培训使用。

请直接从下方 **按 Session 分类的 Lab** 选择简体中文实作页面。

每个 Lab 页面的标题正下方都有三语切换选项。

## 按 Session 分类的 Lab

### Session 0 - Prebuilt Agents

| Agent | Retail 场景 | Lab |
|---|---|---|
| Analyst | 分析 360 条 Tailwind Rewards 问卷、取货延迟与渠道满意度 | [开启](../session-0-analyst/zh-cn/index.md) |
| Researcher | 根据虚构内部资料与外部趋势研究，生成附带引用的 Mega Sale 全渠道筹备简报 | [开启](../session-0-researcher/zh-cn/index.md) |
| Prompt Coach | 将模糊的门店运营需求改写成可重复使用且可验证的提示词 | [开启](../session-0-prompt-coach/zh-cn/index.md) |
| Idea Coach | 压力测试白金会员预售与两小时取货提案 | [开启](../session-0-idea-coach/zh-cn/index.md) |
| Writing Coach | 修订门店经理公告与 Tailwind Rewards 会员预告 | [开启](../session-0-writing-coach/zh-cn/index.md) |

每个 Session 0 页面都包含智能体不可用时的备用步骤。

---

### Session 1 - Agent Builder（Ask HR）

- [前往 Lab](../session-1-ask-hr/zh-cn/index.md)

**场景**

HR 每天约有 20% 的时间在回答相同的休假问题。答案分散在一份很长的人事指南中，而且部分规则会因员工在门店还是总部工作而不同。员工在提交 MyHR（公司的人事系统）之前，也需要帮助撰写休假申请。

Mega Sale Week 前后问题更集中，HR 会听到来自各部门的相同提问：

- 我可以在特卖期间休假吗？
- 我可以把加班费换成调休吗？
- 我可以在特价商品上使用员工折扣吗？

**为什么需要这个智能体？**

建立 Ask HR，让它根据人事指南回答休假与福利问题，并帮助员工按规则准备休假申请。

- **适用对象：**所有员工，包括门店人员、门店经理与总部团队
- **使用资料：**Employee Leave & Benefits Guide
- **功能：**
  - 回答休假与福利问题，并指出指南中的章节
  - 规则不同时，询问使用者在门店还是总部工作
  - 起草休假申请并按规则检查
- **带来的改变：**员工可随时在数秒内取得答案，HR 减少重复回答，休假申请第一次就更符合规则。

---

### Session 1 - Agent Builder（Sale Performance Analyst）

- [前往 Lab](../session-1-sale-performance-analyst/zh-cn/index.md)

**场景**

每家门店的销售记录都集中在一份电子表格中。销售分析师每天上午约花一小时，将数据整理成管理层销售摘要。

Mega Sale Week 期间工作量更大，所有人每天都希望从数据中迅速取得答案：

- 最佳销售日与热门商品
- 库存不足的门店
- 每日上午提供给管理层的快速摘要

**为什么需要这个智能体？**

建立 Sale Performance Analyst，依据 Tailwind Traders 的业务规则分析 Mega Sale 销售数据，并生成固定格式的每日快报。

- **适用对象：**Finance、Trading & Merchandising、Store Operations、Marketing 与 Management
- **使用资料：**Mega Sale 销售数据（每行对应一个商品、门店与日期的 Excel 文件）
- **功能：**
  - 按 Tailwind Traders 规则回答销售、商品与门店问题（例如低库存定义为少于 20 件）
  - 使用代码计算每个数字并绘制图表
  - 以固定格式生成管理层每日快报
- **带来的改变：**所有人都能依据公司规则取得经过计算而非估计的答案，管理层每天收到相同版式的快报。

Microsoft 365 Copilot 已内置 Analyst。本 Lab 会用同一份文件进行三种分析（内置 Analyst、自定义 Sale Performance Analyst，以及加上每日快报 skill 的自定义智能体），再判断各工具最适合的工作。

---

### Session 2 - Copilot Studio（Ask HR）

- [前往 Lab](../session-2-ask-hr/zh-cn/index.md)

**场景**

员工仍会重复询问相同的休假与福利问题，HR 也持续投入大量时间处理。Mega Sale Week 期间，提问量增加，政策检查也更讲求时效。

**为什么要在 Session 2 建立这个智能体？**

在 Copilot Studio 建立 Leave Pre-check 流程，让智能体按固定顺序收集休假信息、应用日期计算与业务规则，并在正式提交前生成一致的预检结果。

- **适用对象：**正在准备休假申请的员工，以及审核合规申请的 HR 团队
- **使用资料：**Employee Leave & Benefits Guide 与 Copilot Studio 的结构化决策逻辑
- **功能：**
  - 通过引导式流程收集休假申请信息
  - 应用规则检查（包括时间与政策条件）
  - 生成一致的预检结果
- **带来的改变：**减少不完整或不符合政策的申请进入 HR，员工在正式提交前也能取得清楚指引。

---

### Session 2 - Copilot Studio（Mega Sale Assistant）

- [前往 Lab](../session-2-mega-sale-assistant/zh-cn/index.md)

**场景**

总部 Store Operations 团队每天约回答门店 50 个电话或 Teams 问题。答案散布在一份手册、门店指南与 FAQ 中，门店必须打电话或发消息等待总部回复。

Mega Sale Week 期间，问题量会增加为三倍：

- 陈列必须在什么时候前完成？
- 哪些商品不适用折扣？
- 可以在特价上再使用优惠券吗？

**为什么需要这个智能体？**

建立 Mega Sale Assistant，让它根据官方特卖文件回答问题，并为门店问题提供分步处理流程。

- **适用对象：**参与 Mega Sale Week 的所有人，包括门店团队、门店经理，以及 Store Operations、Trading & Merchandising、Marketing、Finance、Customer Service 等总部团队
- **使用资料：**Mega Sale Playbook、Store Execution Guide 与 Mega Sale FAQ
- **功能：**
  - 回答特卖问题并注明来源文件
  - 为门店问题提供分步处理流程：现在该做什么、由谁批准、何时升级
  - 文件没有答案时，明确说明并建议询问对象
- **带来的改变：**所有团队有单一提问入口，总部减少重复电话与消息，每家门店都能以相同方式处理问题。
