---
title: Tailwind Traders 电子制造业 Labs（简体中文）
lang: zh-Hans
---

# Tailwind Traders 电子制造业 Labs（简体中文）

[English](../index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 MS-4019 实作 Lab 首页](../../zh-cn/index.md)

欢迎使用 **Tailwind Traders Electronics Manufacturing Labs**。这组 Lab 以虚构的全球电子制造／EMS-ODM 公司为背景，先使用 Microsoft 365 Copilot 的 5 个 M02 预建智能体分析供应商、研究量产筹备、优化提示词、压力测试提案并改进沟通；接着使用 Agent Builder 建立可回答人事问题、分析产线数据并生成固定格式每日快报的智能体。全程无需编写代码。

## Lab 场景

Tailwind Traders 在桃园、新竹、高雄与槟城设有 4 座 Final Assembly and Test（FATP）工厂，并设有总部与研发中心。每年 10 月 15–21 日是 **Peak Shipment Week**，10 月 12–14 日则为换线与备料期。

这个旺季期间，生产、供应链、质量工程、工业工程、人力资源与运营分析团队会同时需要：

- 一致且可追溯的人事政策回答
- 正确判读 2,800 条日班／夜班量产数据
- 相同格式的每日产线快报
- 明确区分“分析一次”与“可重复使用的业务规则”

> [!IMPORTANT]
> Tailwind Traders 与所有工厂、人物、政策、产品、日期与数字均为虚构，仅供培训使用。

## Session 0 - Prebuilt Agents

| Agent | Electronics Manufacturing 场景 | Lab |
|---|---|---|
| Analyst | 分析 4 座 FATP 工厂、10 家供应商的 360 条 Q3 IQC 与 OTD 审核 | [开启](../session-0-analyst/zh-cn/index.md) |
| Researcher | 汇总 AI 服务器／汽车电子量产筹备、供应商风险与公开趋势 | [开启](../session-0-researcher/zh-cn/index.md) |
| Prompt Coach | 将夜班交接与供应商议题改写为可执行、可验证的提示词 | [开启](../session-0-prompt-coach/zh-cn/index.md) |
| Idea Coach | 压力测试 TW-C2／MY-P4 AOI 与快速换线试点 | [开启](../session-0-idea-coach/zh-cn/index.md) |
| Writing Coach | 改写 Tier-1 客户排程通知与跨厂换线备忘录 | [开启](../session-0-writing-coach/zh-cn/index.md) |

## Session 1 - Agent Builder

### Ask HR

- [开启 Lab](../session-1-ask-hr/zh-cn/index.md)
- 建立只根据《员工休假与福利指南》回答的人事智能体。
- 添加 Leave request drafter skill，预检通知期、班次与 Peak Shipment 休假限制。

### Factory Performance Analyst

- [开启 Lab](../session-1-factory-performance-analyst/zh-cn/index.md)
- 分析包含 2,800 条、50 个 SKU 的 7 日量产数据。
- 比较内置 Analyst、自定义智能体，以及智能体 + 固定格式 Skill。

## 开始前准备

| 你需要 | Session 0 - Prebuilt Agents | Ask HR | Factory Performance Analyst |
|---|:---:|:---:|:---:|
| 可访问 Microsoft 365 Copilot Chat 的工作帐户 | ✅ | ✅ | ✅ |
| 对应的预建智能体（Analyst／Researcher／Prompt Coach／Idea Coach／Writing Coach；取决于许可证、推出进度与管理员策略） | ✅ | – | – |
| 可上传或离线阅读本 Lab 提供的虚构 Excel／PDF／Word 文件 | ✅ | – | – |
| 支持嵌入式 PDF／Excel 知识的 **Microsoft 365 Copilot 许可证**或 **Copilot Studio 即用即付（Copilot Credits）** | – | ✅ | ✅ |
| 仅有免费 Copilot Chat、未启用用量计费 | 仅限“不使用 Work 来源”的 Session 0 备用步骤 | ❌ | ❌ |
| Agent Builder 的智能体／Skills 功能 | – | ✅ | ✅ |
| 内置 Analyst（需要 Microsoft 365 Copilot 许可证） | Analyst Lab | – | Round 1 |
| Code Interpreter／数据分析能力 | 取决于智能体提供方式 | – | ✅ |
| 本 Lab 提供的文件或 Skill ZIP | ✅ | ✅ | ✅ |
