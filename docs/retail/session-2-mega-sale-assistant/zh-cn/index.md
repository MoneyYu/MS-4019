---
layout: default
title: Session 2 - Mega Sale Assistant（简体中文）
lang: zh-Hans
---

# Session 2 - Mega Sale Assistant（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 Retail Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（一家模拟的健康与美容零售商）中完成本实验。

> Tailwind Traders 是虚构公司。请先阅读[公司简介](../../zh-cn/index.md)。

在 Session 1 中，Mega Sale Assistant 主要回答促销政策问题。  
本实验会把该用例迁移到 **Copilot Studio**，并加入结构化 **Report a store issue** 流程。

这样智能体既能做政策问答，也能按固定格式收集门店问题、识别紧急等级并发送确认邮件。

- **工具：**Microsoft Copilot Studio（standard harness）
- **预计时间：**60-75 分钟
- **难度：**入门，不需要写代码（复制粘贴公式）

你将学会如何：

- 用 topic 做标准化问题上报
- 用变量和条件分支做紧急程度判断
- 自动生成报告编号
- 通过 Outlook connector 发送确认信息

---

## 开始前准备

开始前请逐项确认。点击文件名可下载，建议保存到容易找到的位置。

> 所有文件均为**虚构内容**，仅用于培训。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | **Copilot Studio** 访问权限 | 打开 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) |
| [ ] | 可构建的 **environment** | 使用培训/开发环境 |
| [ ] | Outlook 邮箱（Task 4） | 用于 Office 365 Outlook connector |
| [ ] | 文件 1（PDF）：[`Mega-Sale-Playbook.pdf`](Mega-Sale-Playbook.pdf) | 促销规则与政策 |
| [ ] | 文件 2（Word）：[`Store-Execution-Guide.docx`](Store-Execution-Guide.docx) | 门店执行流程 |
| [ ] | 文件 3（Word）：[`Mega-Sale-FAQ.docx`](Mega-Sale-FAQ.docx) | 常见问题 |

---

## 场景

Mega Sale 期间，Store Operations 会收到大量门店问题。  
这些问题来自电话、聊天等不同渠道，格式不统一，经常缺关键信息。

这会导致两件事：

1. 需要反复追问补资料
2. 影响价格的紧急问题无法优先处理

Tailwind Traders 需要一个既能答政策、又能标准化收集问题并分级的助手。

---

## Task 1 - 创建 Mega Sale Assistant

### Task 1.1 - 创建智能体

1. 打开 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)。
2. 确认 environment 正确。
3. 选择 **Agent**（或 **Agents**）> **New agent** > **Agent (Standard)**。
4. 填写：

   - Name:

     ```text
     Mega Sale Assistant
     ```

   - Schema name:

     ```text
     lab_megasale
     ```

5. 点击 **Create**。

### Task 1.2 - 配置 description 与 instructions

在 **Overview** > **Details** > **Edit** 中设置：

- Description:

  ```text
  Answers Mega Sale questions and captures store issue reports in a standard flow.
  ```

- Instructions:

  ```text
  # Role
  You are Mega Sale Assistant.

  # What you do
  - Answer questions about sale dates, discount rules, exclusions, coupons,
    checkout, labels, stockout handling, and escalation.
  - Use only uploaded knowledge files and cite source context.
  - When users need to report a store incident, use the
    "Report a store issue" topic.

  # How you answer
  - Keep answers concise and practical.
  - Use numbered steps for operational procedures.

  # Boundaries
  - Do not guess when source information is missing.
  - Do not expose employee or customer personal data.
  ```

6. 点击 **Save**。

### Task 1.3 - 添加知识并快速测试

1. 打开 **Knowledge**。
2. 上传：
   - `Mega-Sale-Playbook.pdf`
   - `Store-Execution-Guide.docx`
   - `Mega-Sale-FAQ.docx`
3. 在测试面板发送：

   ```text
   Which items are excluded from the sale discount?
   ```

**Expected result：**返回排除商品，并依据知识文件回答。

---

## Task 2 - 构建 topic：Report a store issue

### Task 2.1 - 创建 topic 基本信息

1. 打开 **Topics** > **Add a topic** > **From blank**。
2. 设置：

- Name:

  ```text
  Report a store issue
  ```

- Description:

  ```text
  Collects store issue details, assigns priority, and sends confirmation.
  ```

- Model description:

  ```text
  Use this topic when staff want to report issues such as stockout,
  label error, discount not applying, or customer complaint.
  ```

3. 添加 **Send a message**：

   ```text
   I can help you report a store issue. I need 4 quick details.
   ```

### Task 2.2 - 添加 4 个问题节点

1. 问题 1：

   - Text:

     ```text
     What is your store code? (for example, S012)
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     StoreCode
     ```

2. 问题 2：

   - Text:

     ```text
     What type of issue is it?
     ```

   - Identify：**Multiple choice options**
   - 选项：

     ```text
     Out of stock
     ```

     ```text
     Price label error
     ```

     ```text
     Discount not applied at checkout
     ```

     ```text
     Customer complaint
     ```

     ```text
     Other
     ```

   - Variable:

     ```text
     IssueType
     ```

3. 问题 3：

   - Text:

     ```text
     Which product is affected? Enter product name, or type N/A.
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     ProductName
     ```

4. 问题 4：

   - Text:

     ```text
     Please describe the issue in one or two sentences.
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     IssueDetails
     ```

> 如果多选题后自动生成了 Condition 节点，请先删除，Task 3 再自行加入规则。

---

## Task 3 - 添加分级逻辑与总结输出

### Task 3.1 - 生成报告编号

添加 **Set a variable value**：

- Variable：`ReportID`
- Formula：

  ```text
  "MS-" & Text(Now(), "mmdd-hhmmss")
  ```

### Task 3.2 - 判断优先级

1. 先初始化变量：

   - Variable：`Priority`
   - Value：

     ```text
     ""
     ```

2. 添加条件：

- 如果 `IssueType = Price label error` 或 `Discount not applied at checkout`：
  - 设置 `Priority`：

    ```text
    Urgent
    ```

  - 发送消息：

    ```text
    This issue is URGENT because it affects the price customers pay.
    ```

- All other conditions：
  - 设置 `Priority`：

    ```text
    Standard
    ```

### Task 3.3 - 输出报告摘要

添加 **Send a message**：

```text
Your report has been logged.

Report ID: {Topic.ReportID}
Priority: {Topic.Priority}
Store: {Topic.StoreCode}
Issue type: {Topic.IssueType}
Product: {Topic.ProductName}
Details: {Topic.IssueDetails}
```

---

## Task 4 - 发送确认邮件

### Task 4.1 - 添加 Outlook 工具

1. 打开 **Tools** > **Add a tool**。
2. 添加 connector：**Office 365 Outlook** > **Send an email (V2)**。
3. 如需授权则创建连接。
4. 将工具使用方式设置为 **Only when referenced by topics or agents**。
5. 保存。

### Task 4.2 - 创建全局邮件变量

在 topic 流程中新增：

1. `Global.EmailSubject`：

   ```text
   "[Store Issue] " & Topic.ReportID & " - " & Topic.Priority & " - Store " & Topic.StoreCode
   ```

2. `Global.EmailBody`：

   ```text
   "<p>A new store issue has been reported.</p>" &
   "<p><b>Report ID:</b> " & Topic.ReportID & "<br>" &
   "<b>Priority:</b> " & Topic.Priority & "<br>" &
   "<b>Store:</b> " & Topic.StoreCode & "<br>" &
   "<b>Issue type:</b> " & Text(Topic.IssueType) & "<br>" &
   "<b>Product:</b> " & Topic.ProductName & "<br>" &
   "<b>Details:</b> " & Topic.IssueDetails & "<br>" &
   "<b>Reported by:</b> " & System.User.DisplayName & "</p>"
   ```

### Task 4.3 - 调用 Send an email (V2)

设置输入：

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

然后发送确认消息：

```text
A confirmation email has been sent. Keep your Report ID for follow-up.
```

---

## Task 5 - 端到端测试

1. 先测试知识问答：

   ```text
   When is the store display deadline?
   ```

2. 启动问题上报：

   ```text
   I need to report a store issue
   ```

3. 测试紧急路径：
   - Store code: `S012`
   - Issue type: `Discount not applied at checkout`
   - Product: `HydraGlow Hydrating Toner 200ml`
   - Details: `The discount is not applied at checkout.`

4. 再测试标准路径：
   - Issue type: `Out of stock`

检查结果：

- 价格类问题应为 **Urgent**
- 非价格类问题应为 **Standard**
- 能生成 `ReportID`
- 邮件内容字段完整

---

## 总结

你已经完成 Mega Sale Assistant 的结构化问题上报流程：

- 知识驱动问答
- 标准化问题采集
- 优先级分流
- 邮件通知交接

### 关键结论

当业务需要固定步骤、必填字段与稳定路由结果时，应优先使用 Copilot Studio topic。

---

## Note: If Outlook connector isn't available

如果 Office 365 Outlook 被策略阻止：

1. 跳过 Task 4。
2. 保留聊天中的摘要输出。
3. 在结尾补充：

```text
Please copy this report and send it to the Mega Sale project mailbox.
```

