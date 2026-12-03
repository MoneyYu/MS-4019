---
layout: default
title: Session 2 - Ask HR（简体中文）
lang: zh-Hans
---

# Session 2 - Ask HR（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 Retail Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（一家模拟的健康与美容零售商）中完成本实验。

> Tailwind Traders 是虚构公司。请先阅读[公司简介](../../zh-cn/index.md)。

在 Session 1 中，Ask HR 已经能回答政策问题并草拟请假申请。  
本实验会把同一用例迁移到 **Copilot Studio**，并加入引导式 **Leave pre-check** 流程。

该流程会收集角色、请假类型与日期，自动检查规则，再给出可直接使用的预检结果。

- **工具：**Microsoft Copilot Studio（standard harness）
- **预计时间：**60-75 分钟
- **难度：**入门到中级，不需要写代码（复制粘贴公式）

你将学会如何：

- 用 topic 搭建固定问答流程
- 用变量保存答案并做日期计算
- 用条件分支实现多规则判断
- 通过 Outlook connector 发送预检结果

---

## 开始前准备

开始前请逐项确认。点击文件名可下载，建议保存到容易找到的位置。

> 所有文件均为**虚构内容**，仅用于培训。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | **Copilot Studio** 访问权限 | 打开 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) 并登录 |
| [ ] | 可构建的 **environment** | 在右上角选择可用环境 |
| [ ] | Outlook 邮箱（Task 4） | 用同一账号使用 Office 365 Outlook connector |
| [ ] | 文件 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | Ask HR 的知识来源文件 |

---

## 场景

HR 每天都会重复回答请假问题。到了 Mega Sale 前后，请假请求量更高，因信息不完整被退回的情况也更多。

Tailwind Traders 希望 Ask HR 同时做到两件事：

1. 回答政策问题
2. 在员工提交 MyHR 前完成结构化预检

---

## Task 1 - 在 Copilot Studio 创建 Ask HR

### Task 1.1 - 创建智能体

1. 打开 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)。
2. 确认 environment 正确。
3. 选择 **Agent**（或 **Agents**）> **New agent** > **Agent (Standard)**。
4. 填写：

   - Name:

     ```text
     Ask HR
     ```

   - Schema name:

     ```text
     lab_askhr
     ```

5. 点击 **Create**。

### Task 1.2 - 配置 description 与 instructions

在 **Overview** > **Details** > **Edit** 中设置：

- Description:

  ```text
  Answers leave and benefits questions and runs a leave pre-check before submission.
  ```

- Instructions:

  ```text
  # Role
  You are Ask HR, the leave and benefits helper.

  # What you do
  - Answer questions about leave types, leave application steps, overtime and
    time off in lieu, leave restrictions, and benefits.
  - Use only the Employee Leave & Benefits Guide and mention the source section.
  - When users want to check leave dates or eligibility, use the
    "Leave pre-check" topic.

  # Boundaries
  - Do not access personal leave balance.
  - Do not discuss other employees' personal information.
  - Do not approve or submit leave requests. Users submit in MyHR.
  ```

6. 点击 **Save**。

### Task 1.3 - 添加知识并快速测试

1. 打开 **Knowledge**。
2. 上传 `Employee-Leave-and-Benefits-Guide.pdf`。
3. 在测试面板发送：

   ```text
   How many days of marriage leave do I get?
   ```

**Expected result：**返回 **5 days**，并给出来源依据。

---

## Task 2 - 构建 topic：Leave pre-check

### Task 2.1 - 创建 topic 基本信息

1. 打开 **Topics** > **Add a topic** > **From blank**。
2. 设置：

- Name:

  ```text
  Leave pre-check
  ```

- Description:

  ```text
  Checks an employee leave request against policy rules before MyHR submission.
  ```

- Model description:

  ```text
  Use this topic when users want to check leave dates, leave eligibility,
  or leave request readiness before submission.
  ```

3. 添加 **Send a message**：

   ```text
   Let's run a leave pre-check before you submit in MyHR. I will ask 4 quick questions.
   ```

### Task 2.2 - 添加 4 个问题节点

1. 问题 1：

   - Text:

     ```text
     What's your role?
     ```

   - Identify：**Multiple choice options**
   - 选项：

     ```text
     Store staff
     ```

     ```text
     Head office
     ```

   - Variable:

     ```text
     Role
     ```

2. 问题 2：

   - Text:

     ```text
     What type of leave?
     ```

   - Identify：**Multiple choice options**
   - 选项：

     ```text
     Annual leave
     ```

     ```text
     Personal leave
     ```

     ```text
     Sick leave
     ```

     ```text
     Marriage leave
     ```

     ```text
     Bereavement leave
     ```

     ```text
     Other
     ```

   - Variable:

     ```text
     LeaveType
     ```

3. 问题 3：

   - Text:

     ```text
     What's the first day of your leave?
     ```

   - Identify：**Date**
   - Variable:

     ```text
     StartDate
     ```

4. 问题 4：

   - Text:

     ```text
     What's the last day of your leave?
     ```

   - Identify：**Date**
   - Variable:

     ```text
     EndDate
     ```

> 如果多选题后自动生成了 Condition 节点，请先删除，Task 3 会自己配置规则。

---

## Task 3 - 添加计算与规则判断

### Task 3.1 - 创建计算变量

按顺序添加 **Set a variable value**：

1. `RestrictionStart`：

   ```text
   Date(Year(Topic.StartDate), 11, 28)
   ```

2. `RestrictionEnd`：

   ```text
   Date(Year(Topic.StartDate), 12, 7)
   ```

3. `LeaveDays`：

   ```text
   DateDiff(Topic.StartDate, Topic.EndDate, TimeUnit.Days) + 1
   ```

4. `NoticeDays`：

   ```text
   DateDiff(Today(), Topic.StartDate, TimeUnit.Days)
   ```

5. `InRestriction`：

   ```text
   Topic.StartDate <= Topic.RestrictionEnd && Topic.EndDate >= Topic.RestrictionStart
   ```

### Task 3.2 - 校验日期先后顺序

添加条件：

- 如果 `LeaveDays < 1`，发送：

  ```text
  The last day is earlier than the first day. Please restart and check your dates.
  ```

- 然后执行 **End current topic**。

### Task 3.3 - 判断 restriction 结果

1. 先初始化：

   - Variable：`RestrictionResult`
   - Value：

     ```text
     ""
     ```

2. 添加条件分支：

- 分支 1（`LeaveType = Sick leave` 或 `Bereavement leave`）：

  ```text
  OK: Sick and bereavement leave are not limited by the Mega Sale restriction.
  ```

- 分支 2（`InRestriction = true` 且 `Role = Store staff`）：

  ```text
  Warning: Your leave dates are within 28 Nov-7 Dec. Store staff need Area Manager approval.
  ```

- 分支 3（`InRestriction = true` 且 `Role = Head office`）：

  ```text
  Warning: Your leave dates are within 28 Nov-7 Dec. Head office needs department head approval.
  ```

- All other conditions：

  ```text
  OK: Your leave dates are outside the Mega Sale restriction period.
  ```

### Task 3.4 - 判断 notice 结果

1. 先初始化：

   - Variable：`NoticeResult`
   - Value：

     ```text
     ""
     ```

2. 添加条件：

- 如果 `LeaveDays >= 3` 且 `NoticeDays >= 0` 且 `NoticeDays < 14`：

  ```text
  Warning: Leave of 3 or more days needs at least 2 weeks notice.
  ```

- All other conditions：

  ```text
  OK: Notice period meets policy.
  ```

### Task 3.5 - 输出统一结果

添加 **Send a message**：

```text
Leave pre-check result

Role: {Topic.Role}
Leave type: {Topic.LeaveType}
Dates: {Topic.StartDate} to {Topic.EndDate} ({Topic.LeaveDays} days)

{Topic.RestrictionResult}
{Topic.NoticeResult}

Next step: submit your leave request in MyHR.
```

---

## Task 4 - 发送结果邮件

### Task 4.1 - 添加 Outlook 工具

1. 打开 **Tools** > **Add a tool**。
2. 添加 connector：**Office 365 Outlook** > **Send an email (V2)**。
3. 如需授权则创建连接。
4. 将工具使用方式设置为 **Only when referenced by topics or agents**。
5. 保存。

### Task 4.2 - 创建全局邮件变量

回到 topic 流程，添加：

1. `Global.EmailSubject`：

   ```text
   "[Leave Pre-check] " & Text(Today(), "yyyy-mm-dd") & " - " & Topic.Role
   ```

2. `Global.EmailBody`：

   ```text
   "<p>Leave pre-check completed.</p>" &
   "<p><b>Role:</b> " & Text(Topic.Role) & "<br>" &
   "<b>Leave type:</b> " & Text(Topic.LeaveType) & "<br>" &
   "<b>Dates:</b> " & Text(Topic.StartDate) & " to " & Text(Topic.EndDate) & "<br>" &
   "<b>Restriction result:</b> " & Topic.RestrictionResult & "<br>" &
   "<b>Notice result:</b> " & Topic.NoticeResult & "</p>"
   ```

### Task 4.3 - 调用 Send an email (V2)

设置输入：

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

然后发送确认消息：

```text
A pre-check summary email has been sent.
```

---

## Task 5 - 端到端测试

至少测试 3 种场景：

1. **Store staff**，restricted period 内请年假
2. **Head office**，restricted period 内请年假
3. restricted period 内请 **Sick leave**

每次都先发送：

```text
I want to check my leave
```

检查以下结果：

- restriction 判断和审批角色正确
- notice 警示仅在触发条件下出现
- 输出后能发送邮件

---

## 总结

你已经在 Copilot Studio 完成 Ask HR 的结构化预检流程：

- 固定字段采集
- 日期计算与规则判断
- 统一结果输出
- 通过 Outlook 做可转发通知

### 关键结论

Agent Builder 适合快速原型；当你需要固定流程、校验、稳定一致输出时，应使用 Copilot Studio topic。

---

## Note: If Outlook connector isn't available

如果 connector 被策略阻止：

1. 跳过 Task 4。
2. 保留聊天中的预检结果输出。
3. 在结尾补充：

```text
Please copy this result and send it to your manager or HR mailbox.
```

