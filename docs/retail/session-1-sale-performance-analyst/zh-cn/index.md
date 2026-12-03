---
layout: default
title: Session 1 - Sale Performance Analyst（简体中文）
lang: zh-Hans
---

# Session 1 - Sale Performance Analyst（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 Retail Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（一家模拟的健康与美容零售商）中完成本实验。

> Tailwind Traders 是虚构公司。请先阅读[公司简介](../../zh-cn/index.md)。

本实验会用同一份销售数据做三轮分析：

1. **Round 1：**使用 Microsoft 365 Copilot 内置的 **Analyst**
2. **Round 2：**创建你自己的 **Sale Performance Analyst**，并写入 Tailwind Traders 业务规则
3. **Round 3：**为你的智能体添加 **skill（技能）**，生成固定格式的每日快报

最后你会对比三轮结果，判断每种方式适合什么场景。

- **工具：**Microsoft 365 Copilot 中的 Analyst 与 Agent Builder
- **预计时间：**60-75 分钟
- **难度：**入门到中级，不需要写代码

你将学会如何：

- 用 Analyst 分析 Excel 文件
- 创建可稳定执行业务规则的智能体
- 通过 skill 固定输出格式
- 对比速度、一致性与配置成本

---

## 开始前准备

开始前请逐项确认。点击文件名可下载，建议保存到容易找到的位置（例如桌面）。

> 所有文件均为**虚构内容**，仅用于培训。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | 可访问 **Microsoft 365 Copilot Chat** 的工作账号 | 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，确认可进入 **Copilot** |
| [ ] | **Analyst** 权限 | 在 Copilot 的 **Agents** 中确认可见 **Analyst**。Analyst 需要 Microsoft 365 Copilot 许可证，且可能有每月使用上限。 |
| [ ] | **Agent Builder** 权限 | 在 Copilot 中确认可见 **Agents & Skills** > **New agent** |
| [ ] | 文件 1（Excel）：[`Mega-Sale-Sales-Data.xlsx`](Mega-Sale-Sales-Data.xlsx) | 三轮都会使用的销售数据。列包括 Date、Store Code、Region、Category、Product、Units Sold、Sales Amount、Stock Remaining |
| [ ] | 文件 2（技能包，.zip）：[`daily-flash-report-skill.zip`](daily-flash-report-skill.zip) | Task 5 使用的现成技能包。**不要解压。** |

---

## 场景

在 Mega Sale 季，每天早上 Tailwind Traders 的销售分析员大约要花 **1 小时**，从一份 Excel 数据里整理管理层摘要。

到了 **Mega Sale Week（12 月 1 日到 7 日）**，需求更高，团队会不断提问：

- “哪一天和哪个品类表现最好？”
- “哪些产品快要缺货？”
- “能不能每天都输出同一版式的快报？”

Microsoft 365 Copilot 已经有 **Analyst**，但 Tailwind Traders 也希望有一个懂公司规则的自定义智能体。

**你的任务：**

1. 用内置 **Analyst** 跑同样 3 个问题
2. 创建 **Sale Performance Analyst**
3. 添加 **daily flash report skill**
4. 对比结果并决定各场景该用哪种方式

---

## Task 1 - 先理解数据与测试问题

在问 AI 之前，先理解数据和业务规则。

### Task 1.1 - 查看数据文件

1. 在 Excel 中打开 `Mega-Sale-Sales-Data.xlsx`。
2. 查看这些列：

   | 列名 | 含义 |
   |---|---|
   | **Date** | 促销日（12 月 1-7 日） |
   | **Store Code** | 门店编号（例如 S03） |
   | **Region** | 门店所属区域 |
   | **Category** | 产品品类（例如 Skincare） |
   | **Product** | 产品名称 |
   | **Units Sold** | 当天销售件数 |
   | **Sales Amount** | 当天销售额（折扣后） |
   | **Stock Remaining** | 当天结束时剩余库存 |

3. 确认数据里**没有**成本和毛利字段。

### Task 1.2 - 记录业务规则

Round 2 与 Round 3 都要使用这些规则：

- **Low stock** 定义为 **少于 20 件**
- 库存类问题使用数据中的**最新日期**
- 给管理层的摘要要先给**结论**

### Task 1.3 - 准备 3 个测试问题

三轮都使用同样的 3 个问题：

**Q1**

```text
促销期间哪一天和哪个品类表现最好？
```

**Q2**

```text
哪些产品有缺货风险？
```

**Q3**

```text
请为管理团队总结 Mega Sale 的销售表现。
```

### Task 1.4 - 准备对比表

复制下表到你的笔记或文档中，后续逐步填写：

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| 数字是否正确 | | | |
| Q2 是否使用 low-stock 规则（<20） | | | |
| Q3 是否先给结论 | | | |
| 回复速度 | | | |
| 配置成本 | | | |
| 输出一致性 | | | |

---

## Task 2 - Round 1：使用内置 Analyst

### Task 2.1 - 打开 Analyst 并上传文件

1. 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 并进入 **Copilot**。
2. 在 **Agents** 中打开 **Analyst**。
3. 在聊天中上传 `Mega-Sale-Sales-Data.xlsx`。

### Task 2.2 - 发送 3 个问题

1. 发送 Q1：

   ```text
   促销期间哪一天和哪个品类表现最好？
   ```

2. 发送 Q2：

   ```text
   哪些产品有缺货风险？
   ```

3. 发送 Q3：

   ```text
   请为管理团队总结 Mega Sale 的销售表现。
   ```

4. 填写对比表中的 **Round 1** 列。

**观察重点：**

- Analyst 推理完整，但通常更慢
- 如果你不明确给规则，Q2 可能不会使用 Tailwind Traders 的 low-stock 定义
- Q3 的输出格式在不同对话里可能变化
- 下次换人使用时，仍需重新上传文件并说明规则

---

## Task 3 - Round 2：创建 Sale Performance Analyst

这一轮沿用 Session 1 Ask HR 的改写逻辑：

1. 先在 **Message Agent Builder** 里描述智能体
2. 再到 **Configure** 中审阅和强化指令

### Task 3.1 - 打开 Agent Builder

1. 在 Copilot 中选择 **Agents & Skills** > **New agent**。

### Task 3.2 - 描述智能体

1. 复制并发送到 **Message Agent Builder**：

   ```text
   创建一个名为“Sale Performance Analyst”的智能体。
   它用于分析我的 Mega Sale Week 销售 Excel 数据。
   所有数字和图表都必须用代码计算，不允许估算。
   回答格式要求：先用一句话给结论，再给关键数字，
   最后给最多 3 条“这意味着什么”。
   它必须执行以下规则：
   - Low stock 定义为少于 20 件。
   - 库存问题必须使用数据中的最新日期。
   - 如果数据里没有成本或毛利，必须明确写“数据中没有”。
   语气要清晰、务实，适合业务用户阅读。
   ```

### Task 3.3 - 强化生成后的 Instructions

1. 在 **Configure** 打开 **Instructions**。
2. 将内容替换为：

   ```text
   # Role
   You are Sale Performance Analyst.

   # What you do
   - Analyze Mega Sale sales data from the workbook.
   - Use code for every numeric answer. Do not estimate.
   - Create charts when helpful.

   # Business rules
   - Mega Sale Week is 1-7 December.
   - "Low stock" means fewer than 20 units remaining.
   - For stock questions, use the most recent date in the workbook.
   - Sales Amount is after discounts.
   - Cost and margin are not in this data.

   # How you answer
   - Start with one-sentence conclusion.
   - Then provide a compact table of key numbers.
   - Then add up to 3 bullet points: "What this means".
   - State assumptions when needed.
   - Use whole numbers for money and units.

   # Boundaries
   - Do not invent missing data.
   - If a question needs cost or margin, answer "Not in the data".
   ```

### Task 3.4 - 添加知识与 Starter prompts

1. 在 **Knowledge** 上传 `Mega-Sale-Sales-Data.xlsx`。
2. 在 **Starter prompts** 添加：

- **Starter prompt 1**
  - Title:

    ```text
    Best day and category
    ```

  - Message:

    ```text
    促销期间哪一天和哪个品类表现最好？
    ```

- **Starter prompt 2**
  - Title:

    ```text
    Low stock check
    ```

  - Message:

    ```text
    哪些产品有缺货风险？
    ```

- **Starter prompt 3**
  - Title:

    ```text
    Management summary
    ```

  - Message:

    ```text
    请为管理团队总结 Mega Sale 的销售表现。
    ```

3. 选择 **Create**。

---

## Task 4 - Round 2：测试你的智能体

### Task 4.1 - 发送同样 3 个问题

1. 发送 Q1。
   - **Expected result：**最佳日期是 **12 月 1 日**，最佳品类是 **Skincare**。
2. 发送 Q2。
   - **Expected result：**使用 low-stock 规则 **< 20 件**。
3. 发送 Q3。
   - **Expected result：**先结论，再关键数字，再“这意味着什么”。
4. 填写对比表中的 **Round 2** 列。

### Task 4.2 - 手工校验一个数字

1. 在 Excel 里筛选 `Date = 1 December`，查看 `Sales Amount` 总额。
2. 在智能体里发送：

   ```text
   12 月 1 日的总销售额是多少？
   ```

3. 和 Excel 对比。如有差异，再发送：

   ```text
   请展示你用于计算的代码。
   ```

---

## Task 5 - Round 3：添加 daily flash report skill

管理层希望每天看到同一结构的快报，这正是 skill 适合的场景。

### Task 5.1 - 上传技能包

1. 打开 **Agents & Skills**。
2. 在 **Sale Performance Analyst** 右侧点 **...** > **Edit**。
3. 在 **Skills** 中点 **Add**。
4. 上传 `daily-flash-report-skill.zip`（不要解压）。
5. 检查 skill 的 `name`、`description` 和模板文件。
6. 点 **Update**。

### Task 5.2 - 测试技能

逐条发送并核对结果：

**Test-1**

```text
请生成 12 月 2 日的 flash report。
```

**Expected result：**使用模板结构，并包含按品类统计的图表。

**Test-2**

```text
请生成 12 月 5 日的 flash report。
```

**Expected result：**和 Test-1 结构一致；low-stock 仍按 `< 20` 判断。

**Test-3**

```text
请生成最新日期的 flash report。
```

**Expected result：**使用数据中的最新日期，并明确说明用了哪一天。

**Test-4**

```text
促销期间哪一天和哪个品类表现最好？
```

**Expected result：**返回普通分析回答（Q1），而不是 flash report 模板。

然后再发送一次 Q3，并填写 **Round 3** 列。

---

## Task 6 - 对比并做决策

查看你的对比表，并回答：

- 什么场景用内置 **Analyst**？
- 什么场景用自定义 **Sale Performance Analyst**？
- 什么场景用 **agent + skill**？

常见结论：

- **Analyst：**适合一次性、深度、陌生数据分析
- **自定义 agent：**适合同一数据、重复问题、固定规则
- **agent + skill：**适合必须固定格式的重复输出（例如每日快报）

---

## 总结

你已经完成三轮同数据、同问题对比：

- 使用了内置 **Analyst**
- 构建了带业务规则的 **Sale Performance Analyst**
- 添加了 **daily flash report skill**
- 对比了正确性、一致性、速度和配置成本

### 关键结论

Analyst 擅长通用分析；当组织需要共享规则与稳定输出时，自定义 agent + skill 更适合。

---

## Note: If Analyst isn't available

如果你的租户暂时没有 Analyst，可按以下参考行为填写 Round 1：

- Q1 通常会识别 **12 月 1 日** 和 **Skincare**
- Q2 可能使用通用风险定义，不一定是 `< 20`
- Q3 通常较详细，但结构可能变化

按此完成 Round 1 后，继续做 Round 2 和 Round 3。

## Note: If Skills aren't available

如果环境里没有 **Skills**，可把 daily flash report 步骤直接写进 **Instructions**：

```text
When asked for a daily flash report:
1. Confirm report date. If missing, use the latest date in the data.
2. Use code for all numbers.
3. Compare with previous day when applicable.
4. Output in fixed sections: Headline, Key numbers, Top 5 products,
   Low-stock alert (<20), and Actions for today.
5. If data is missing, say "Not in the data".
```

