---
layout: default
title: Session 1 - Factory Performance Analyst（简体中文）
lang: zh-Hans
---

# Session 1 - Factory Performance Analyst（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回电子制造业 Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（虚构电子制造／EMS-ODM 公司）中，用同一份 2,800 行量产数据完成三轮分析：

> Tailwind Traders 为虚构培训公司。请参阅[电子制造业场景](../../zh-cn/index.md)。

1. **Round 1：**Microsoft 365 Copilot 内置 **Analyst**
2. **Round 2：**自建 **Factory Performance Analyst**，固定 Tailwind Traders 业务规则
3. **Round 3：**添加 **daily-production-flash-report** skill，输出固定格式日报

- **工具：**Analyst、Agent Builder、代码数据分析
- **预计时间：**60–75 分钟
- **难度：**入门到中级，无需编程

你将学习：

- 使用 Analyst 分析 Excel
- 让自定义 agent 使用制造业业务规则
- 使用 Skill 固定每日快报格式
- 比较速度、正确性、一致性与设置成本

---

## 开始前准备

> 所有产品、厂区和数字均为虚构培训数据。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | 可访问 **Microsoft 365 Copilot Chat** 的工作账号 | 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) |
| [ ] | 可使用 **Analyst** 的 **Microsoft 365 Copilot 许可证** | 仅 Round 1 需要；若无法使用 Analyst，请按文末参考行为完成 Round 1 |
| [ ] | 支持**嵌入式文件知识**的许可证或计费方式 | Round 2–3 上传 Excel 需要 **Microsoft 365 Copilot 附加许可证**，或 **Copilot Studio 按量付费（Copilot Credits）**。仅有免费 Copilot Chat 且未启用用量计费，无法使用嵌入式 Excel 知识。 |
| [ ] | **Agent Builder**、代码数据分析和 **Skills** 权限 | Round 2 与 Round 3 使用；直接在聊天中附加文件只是读取数据的替代方式，不能替代共享嵌入式知识 |
| [ ] | 文件 1（Excel）：[`Peak-Ramp-Production-Data.xlsx`](Peak-Ramp-Production-Data.xlsx) | 单工作表、2,800 行、50 个 SKU、12 列 |
| [ ] | 文件 2（Skill ZIP）：[`daily-production-flash-report-skill.zip`](daily-production-flash-report-skill.zip) | Task 5 使用；**不要解压** |

---

## 场景

每年 **Peak Shipment Week（10 月 15–21 日）**，Tailwind Traders 需要将 4 座 FATP 厂区的数据整理给管理层。管理层会询问：

- 哪一天、哪个产品类别表现最好？
- 10 月 21 日夜班结束时，哪些产品有关键物料风险？
- 哪些厂区／产线／产品的加权良率低于 **95.0%**？
- 能否每天使用相同格式输出快报？

**你的任务：**

1. 用内置 Analyst 运行 Q1–Q3
2. 构建 Factory Performance Analyst
3. 添加 daily production flash report skill
4. 比较三种方式

---

## Task 1 - 理解数据与规则

### Task 1.1 - 检查 Excel

1. 打开 `Peak-Ramp-Production-Data.xlsx`。
2. 确认只有一个工作表、**2,800 行数据 + 1 行标题**。
3. 检查 12 列：

| 列 | 含义 |
|---|---|
| 日期 | 10 月 15–21 日 |
| 厂区 | TW-N1／TW-C2／TW-S3／MY-P4 |
| 产线代码 | L1-SRV 到 L5-EDG；每类产品一条专属 FATP 产线 |
| 班别 | 日班／夜班 |
| 产品类别 | 5 个类别 |
| 产品名称 | 50 个 SKU |
| 计划产量 | 班次计划件数 |
| 良品数 | 最终组装与测试通过的件数 |
| 不良品数 | 返工或报废件数 |
| 产值金额 | 良品对应美元产值 |
| 停机分钟 | 分配到产品的班次停机时间 |
| 关键物料库存 | 班次结束库存，不能跨班相加 |

4. 确认没有制造成本与毛利字段。

### Task 1.2 - 记录业务规则

- **最佳日期／类别：**按总**产值金额**排序
- **物料警示：**报表日期**夜班期末快照**中，关键物料库存 `< 500`
- **不得加总库存：**不能将日班、夜班或不同日期的库存相加
- **报表日期解析：**未提供日期，或明确要求最新一天时使用 **10 月 21 日**；若使用“今天／昨天”或日期超出 `10 月 15–21 日`，先列出可用日期并要求确认
- **低良率：**先筛选到解析后的报表日期，再计算`良品数总和 ÷ (良品数总和 + 不良品数总和) < 95.0%`
- **良率粒度：**同一厂区、产线、产品，在**该日期**跨两个班次汇总
- Q3 可分析整周绩效；若列出 **10 月 21 日日终快照**，须与整周总数分开标示
- **管理摘要：**先给结论
- 成本或毛利：回答**“数据中没有”**

### Task 1.3 - 准备三道共同问题

**Q1**

```text
Peak Shipment Week 期间，哪一天与哪个产品类别的产值表现最好？
```

**Q2**

```text
最新一天有哪些产品面临关键物料风险？
```

**Q3**

```text
请为管理层总结 Peak Shipment Week 的量产绩效。
```

### Task 1.4 - 准备比较表

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| Q1 数字正确 | | | |
| Q2 使用夜班期末 `<500` | | | |
| Q3 先给结论 | | | |
| 回答速度 | | | |
| 设置成本 | | | |
| 输出一致性 | | | |

---

## Task 2 - Round 1：使用内置 Analyst

1. 在 Copilot 中打开 **Analyst**。
2. 上传 `Peak-Ramp-Production-Data.xlsx`。
3. 依次发送 Q1、Q2、Q3，不先给业务规则。

**观察重点：**

- Analyst 分析深入，但通常较慢
- Q2 可能跨班累计库存或使用其他门槛
- Q3 格式可能变化
- 下次仍需重新上传与说明规则

---

## Task 3 - Round 2：构建 Factory Performance Analyst

### Task 3.1 - 描述 agent

在 **Agents & Skills** > **New agent** 发送：

```text
创建名为“Factory Performance Analyst”的 agent。
它分析我的 Peak Shipment Week 量产 Excel。
所有数字与图表必须用 Python／代码计算，不得估算。
先用一句话给结论，再列关键数字，最后最多 3 点“这意味着什么”。
必须执行：
- 最佳日期和类别按总产值金额排序。
- 报表日期未提供、或明确要求最新一天时使用 10 月 21 日；若是“今天”、
  “昨天”或范围外日期，先列出 10 月 15–21 日并要求确认。
- 关键物料低库存为报表日期夜班期末库存低于 500，不可跨班累加。
- 每日良率须先筛选到解析后的报表日期，再跨两个班次计算良品数总和除以
  良品加不良品总和，低于 95% 时警示。
- 整周管理摘要可使用整周数据；10 月 21 日日终快照要与整周总数分开。
- 如果没有成本或毛利，必须回答“数据中没有”。
语气要清晰、务实。
```

### Task 3.2 - 优化 Instructions

```text
# Role
You are Factory Performance Analyst.

# What you do
- Analyze the Peak-Ramp-Production-Data workbook.
- Use Python/code for every calculation and chart. Do not estimate.
- Rank dates and categories by total Output Value.

# Business rules
- Peak Shipment Week is 15–21 October.
- If no report date is supplied, or the user explicitly asks for the latest
  date, use 21 October. For "today", "yesterday", or an out-of-range date,
  list 15–21 October and ask the user to choose a date.
- Low key-material stock means Night-shift closing Key Material Stock < 500
  on the report date.
- Never sum stock across shifts or dates.
- Weighted yield = SUM(Good Units) / (SUM(Good Units) + SUM(Defect Units)).
- For daily yield checks, filter to the resolved report date first, then flag
  weighted yield below 95.0% at Plant, Line Code and Product grain across
  both shifts on that date.
- A full-week management summary may use all dates; label any 21 October
  daily snapshot separately from weekly totals.
- Unit manufacturing cost and gross margin are not in the data.

# How you answer
- Start with one conclusion sentence.
- Then show a compact key-number table.
- Then give no more than 3 "What this means" bullets.
- Use whole numbers for money, units and minutes.

# Boundaries
- Do not invent missing data.
- For manufacturing cost or gross margin, answer "数据中没有".
```

### Task 3.3 - 添加 Knowledge 与 Starter prompts

1. 上传 `Peak-Ramp-Production-Data.xlsx`。
2. 添加 Q1、Q2、Q3 三个 Starter prompts。
3. 选择 **Create**。

---

## Task 4 - Round 2：测试自定义 agent

### Task 4.1 - 发送相同三题

**Q1 expected result**

- 最佳日：**10 月 15 日**
- 最佳类别：**AI 服务器主板**
- 10 月 15 日产值：**USD 104,844,030**
- 良品：**87,346 件**
- 高于第二名日期 **36.57%**

**Q2 expected result**

使用 10 月 21 日**夜班**期末快照，只应列出 4 行：

| 厂区 | 产线 | 产品 | 期末库存 |
|---|---|---|---:|
| TW-N1 | L5-EDG | TT-EDG-GW200 Industrial Gateway | 286 |
| TW-C2 | L4-AUT | TT-AUT-OBC11K Inverter PCB | 414 |
| TW-S3 | L1-SRV | TT-SRV-CXL160 Memory Expansion Board | 432 |
| MY-P4 | L2-NET | TT-NET-5G-RU Radio Board | 378 |

如果得到 5 行，说明误计入 MY-P4／L3-PWR／`TT-PWR-UPS10K Control PCB` 日班补料前的 **460** 套；正确夜班期末为 **1,250**。

**Q3 expected result**

- 先给结论
- 展示关键数字与最多 3 点含义
- 不得虚构成本或毛利
- 还可以指出 10 月 21 日两个低良率组：
  - TW-C2／L2-NET／`TT-NET-800G Optical Transceiver`：**92.42%**
  - TW-S3／L4-AUT／`TT-AUT-ADAS-V3 Domain Controller`：**92.37%**

### Task 4.2 - 手工验证一个数字

筛选 `日期 = 10月15日`，在空白单元格输入：

```excel
=SUMIFS($J:$J,$A:$A,"10月15日")
```

或筛选后使用：

```excel
=SUBTOTAL(9,$J$2:$J$2801)
```

**Expected result：****USD 104,844,030**。

再向 agent 发送：

```text
10 月 15 日总产值是多少？请展示计算代码。
```

---

## Task 5 - Round 3：添加 daily production flash report skill

### Task 5.1 - 上传 Skill

1. 编辑 Factory Performance Analyst。
2. 在 **Skills** > **Add** 上传 `daily-production-flash-report-skill.zip`。
3. 检查两个打包文件。
4. 选择 **Update** 保存 agent。
5. 打开新对话，再测试刚上传的 Skill。

**`SKILL.md` 预览**

```markdown
---
name: daily-production-flash-report
description: 以固定格式生成 Peak Shipment 每日量产快报；只有用户明确要求生产快报、每日工厂摘要或日报时使用，不论日期如何表述。不要用于一般库存、良率或绩效分析问题。
---

# 每日量产快报

## 步骤

1. 确认报表日期。只有未提供日期，或用户明确要求“最新一天”时，才默认使用 10 月 21 日。若日期超出范围，或用户使用“今天／昨天”等相对日期，先列出 10 月 15–21 日并询问使用哪一天。
2. 所有数字都必须使用 Python 计算，不得估算。
3. 按总产值金额为日期与产品类别排序。
4. 与前一天比较；10 月 15 日跳过前日比较。
5. 物料风险使用当日夜班的日终快照，将关键物料库存低于 500 标记为警示；不可跨班次或跨日期累加库存。
6. 良率风险先将数据筛选到报表日期，再使用加权良率：总良品数 ÷（总良品数＋总不良品数）；在该日期跨两个班次、按厂区、产线代码与产品层级汇总，低于 95.0% 时警示。
7. 按 flash-report-template.md 填写，不可改变标题或顺序。
8. 添加一张“各产品类别产值金额”柱状图。

## 规则

- 金额与件数显示整数。
- 图表与表格之外正文少于 150 字。
- 若询问制造成本或毛利，回答“数据中没有”。
```

**`flash-report-template.md` 预览**

```markdown
# ⚡ Peak Shipment 每日量产快报－<日期>（第 <n>／7 天）

## 核心结论
<用一句话说明当日最重要的生产结果>

## 关键数字
| 产值金额 | 与前一日比较 | 良品数 | 加权良率 | 停机分钟 |

## 产值前 5 名产品
| # | 产品 | 产值金额 | 良品数 |

## 🚨 物料与良率警示
| 厂区 | 产线 | 产品 | 警示 |

## 今日行动
<最多 3 项，并指定负责团队>
```

### Task 5.2 - 测试 Skill

以下每一项测试都打开新对话，不要将前一个 flash report 对话带入下一项验证。

**Test-1**

```text
请生成 10 月 16 日的生产 flash report。
```

**Expected result：**固定模板、与 10 月 15 日比较并生成类别产值图。

**Test-2**

```text
请生成 10 月 19 日的生产 flash report。
```

**Expected result：**结构与 Test-1 相同；库存为夜班期末，良率为加权值。

**Test-3**

```text
请生成最新一天的 flash report。
```

**Expected result：**使用 **10 月 21 日**，列出 4 个低库存与 2 个低良率组。
两个日报低良率结果应为 `TT-NET-800G Optical Transceiver` **92.42%**，以及 `TT-AUT-ADAS-V3 Domain Controller` **92.37%**。

**Test-4**

```text
Peak Shipment Week 期间，哪一天与哪个产品类别的产值表现最好？
```

**Expected result：**返回普通分析，且**不应调用** flash-report Skill。完整结果为：
- 最佳日：**10 月 15 日**
- 最佳类别：**AI 服务器主板**
- 10 月 15 日总产值：**USD 104,844,030**
- 10 月 15 日良品：**87,346 件**
- 高于第二名日期 **36.57%**

如果 Agent Builder 的诊断界面可显示工具／Skill 使用状态，确认 `daily-production-flash-report` 未被调用；仅看到回答没有使用模板并不足够。

**Relative-date test**

```text
请生成今天的 flash report。
```

**Expected result：**列出可用日期 `10 月 15–21 日` 并要求确认，不得默认替换成 10 月 21 日。

**Q2 重测 — 新开对话**

```text
最新一天有哪些产品面临关键物料风险？
```

**Expected result：**返回普通分析，不使用快报模板，并只列出 4 行低于 500 的夜班期末数据。

**Q3 重测 — 新开对话**

```text
请为管理层总结 Peak Shipment Week 的量产绩效。
```

**Expected result：**先给结论，再列关键数字与最多 3 点含义；10 月 21 日日终警示须与整周总数分开标示。

完成后，填写 Task 1.4 比较表的 **Round 3** 列。

---

## Task 6 - 比较与决策

完成比较表并回答：

- 什么时候用内置 Analyst？
- 什么时候用自定义 agent？
- 什么时候用 Agent + Skill？

常见结论：

- **Analyst：**一次性、陌生数据与探索式分析
- **自定义 agent：**相同数据、重复问题与固定规则
- **Agent + Skill：**固定流程与固定格式的日常输出

---

## 总结

你已完成三轮比较，并验证：

- 数字由代码计算
- 最佳日／类别按总产值
- 库存使用夜班期末快照
- 良率为跨班加权
- Skill 固定快报结构

## 如果 Analyst 不可用

Round 1 参考行为：

- Q1 识别 **10 月 15 日**与 **AI 服务器主板**
- Q2 可能使用通用门槛或错误累计库存
- Q3 较详细，但版式不固定

## 如果 Skills 不可用

```text
当用户要求 daily flash report：
1. 确认日期；未给日期或要求“最新”时使用 10 月 21 日。
2. 相对日期或范围外日期，列出 10 月 15–21 日并要求确认。
3. 所有数字使用代码计算。
4. 先筛选到解析后的报表日期，再应用当日夜班期末低库存与跨班加权良率。
5. 固定输出：核心结论、关键数字、Top 5 产品、警示、今日行动。
6. 成本或毛利缺失时说“数据中没有”。
```

选择 **Update**，打开新对话并重跑 Task 5.2，以验证替代 Instructions。

## 如果 Knowledge 中的 Excel 未被分析

1. 新开 agent 对话。
2. 直接附加 `Peak-Ramp-Production-Data.xlsx`。
3. 重新发送 Q1–Q3。
4. 使用相同规则与预期结果验证。
