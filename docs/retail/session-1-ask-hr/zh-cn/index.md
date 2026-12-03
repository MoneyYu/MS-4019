---
layout: default
title: Session 1 - Ask HR（简体中文）
lang: zh-Hans
---

# Session 1 - Ask HR（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回 Retail Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（一家模拟的健康与美容零售商）中完成本实验。

> Tailwind Traders 是虚构公司。请先阅读[公司简介](../../zh-cn/index.md)。

在本实验中，你会先用自然语言描述来创建 **Ask HR** 智能体，让它回答员工请假与福利问题；然后再通过 **skill（技能）** 为它新增能力：按规则预检并起草请假申请。

- **工具：** Microsoft 365 Copilot 中的 Agent Builder
- **预计时间：** 40-55 分钟
- **难度：** 入门，无需编程

你将学会如何：

- 用自然语言描述创建智能体，并查看 Agent Builder 自动生成的指令
- 添加政策文档作为知识源，并校验包含规则与数字的回答
- 设置隐私边界，避免智能体讨论个人数据或他人信息
- 通过“描述生成”和“上传现成包”两种方式添加技能

---

## 开始前准备

开始实验前请逐项确认。点击文件名可下载文件，建议保存到容易找到的位置（如桌面）。

> 所有文件均为虚构内容，仅用于培训。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | 可访问 **Microsoft 365 Copilot Chat** 的工作账号 | 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，确认可进入 **Copilot** |
| [ ] | Microsoft 365 Copilot 中的 **Agent Builder** 权限 | 在 Copilot 中确认可见 **Agents & Skills** > **New agent** |
| [ ] | 文件 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | 智能体回答依据的人资手册：请假类型、申请方式、Mega Sale 期间限制、加班与福利 |
| [ ] | 文件 2（技能包，.zip）：[`leave-request-drafter-skill.zip`](leave-request-drafter-skill.zip) | Task 8.2 用到的现成技能包。**不要解压缩。** |

---

## 场景

Tailwind Traders 的 HR 团队每天大约有 **20% 时间**在反复回答请假问题。答案都在 **Employee Leave & Benefits Guide** 里，但文档很长，且规则会因岗位与请假类型而不同，因此 HR 常常重复回答同样问题。

即使员工知道规则，也常需要帮助来**撰写请假申请**：该写哪些信息、提前通知是否足够、由谁审批。（员工会在公司系统 **MyHR** 查看余额并提交请假申请。）

每年 12 月 1 日到 7 日的 **Mega Sale Week** 前后会更忙，这是全年最繁忙时期之一。活动前，门店员工、店长和总部团队会反复提问：

- *"促销周期间可以请年假吗？"*
- *"促销周加班后，能否调休？"*
- *"员工折扣能否和促销折扣叠加？"*

为减轻 HR 重复工作，公司希望先由智能体处理常见问题，并保持与手册一致的回答。

**你的任务：**

1. 创建 **Ask HR**，用于回答手册内的请假与福利问题。  
2. 为其添加一项技能：按规则预检并起草请假申请。

---

## Task 1 - 通过描述创建智能体

你无需先填写复杂表单，只需要描述你想要的智能体，Agent Builder 就会帮你生成。

### Task 1.1 - 打开 Agent Builder

1. 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 并进入 **Copilot**。  
2. 选择 **Agents & Skills**，再选择 **New agent**。

### Task 1.2 - 描述智能体

1. 复制以下内容，粘贴到 **Message Agent Builder** 输入框并发送：

   ```text
   创建一个名为 "Ask HR" 的智能体。
   它负责回答以下问题：请假类型、请假申请方式、Mega Sale 请假限制期、
   加班与调休、年假结转，以及员工折扣等福利。
   它只能根据我提供的《Employee Leave & Benefits Guide》回答，
   并说明答案来自哪个章节。
   它不能查看任何人的请假余额，也绝不能讨论其他员工的请假或个人情况。
   语气要友好、清晰、简短。
   ```

### Task 1.3 - 检查 Agent Builder 自动生成内容

1. 查看 **Configure** 面板。  
2. 确认 **Name**、**Description**、**Instructions** 已自动填入。  
3. 下滑到 **Skills** 区域。Agent Builder 有时会基于你的描述自动生成 skill，且生成的 **Instructions** 里可能会提到。如果看到了 skill，请先移除（Task 8 会系统讲解如何添加）。如果 **Skills** 为空可跳过。

> [!TIP]
> **Agent Builder 的核心价值**：你用自然语言描述目标，它会生成可运行的智能体；你随时都可在 **Configure** 面板中查看并微调。

---

## Task 2 - 优化指令（Instructions）

自动生成的指令通常是个不错的起点；若想更准确，可以手动改写。本任务将替换为一版更清晰的指令模板。

### Task 2.1 - 阅读自动生成的指令

1. 保持在 **Configure** 面板。  
2. 阅读 **Instructions** 文本，找出它如何映射你在 Task 1.2 的描述。

### Task 2.2 - 替换指令

1. 全选并删除 **Instructions** 现有内容。  
2. 复制并粘贴以下内容到 **Instructions**：

   ```text
   # 角色
   你是 Ask HR，负责请假与福利问答。

   # 你要做什么
   - 回答请假类型、申请流程、Mega Sale 请假限制期、
     加班与调休、年假结转及员工福利等问题。
   - 只能使用《Employee Leave & Benefits Guide》作答，并始终标注依据章节。

   # 回答方式
   - 语气友好、清晰、简短，优先使用要点列表。
   - 当答案取决于员工角色（门店员工或总部员工）或请假类型时，先提出一个简短澄清问题。

   # 你不能做什么
   - 你不能查看任何人的请假余额或记录；涉及个人余额时请引导用户去 MyHR 查看。
   - 绝不讨论其他员工的请假、健康或个人情况。
   - 本指南不覆盖各地劳动法；如涉及法定权益，请建议联系当地 HR 团队。
   - 如果指南没有答案，请明确说明并建议联系 HR。
   ```

> [!TIP]
> 高质量指令通常覆盖四部分：**Role**（角色）、**What you do**（范围/来源）、**How you answer**（格式/语气）、**What you don't do**（边界）。

---

## Task 3 - 添加知识源

本任务为智能体添加 HR 手册作为回答依据。

1. 在 **Configure** 面板进入 **Knowledge**。  
2. 上传 `Employee-Leave-and-Benefits-Guide.pdf`（开始前准备中的文件 1）。  
3. 等待上传完成（上传期间文件会显示灰色）。

---

## Task 4 - 添加启动提示（Starter prompts）

Starter prompts 是用户可点击的示例问题。

1. 在 **Configure** 面板进入 **Starter prompts**。  
2. 添加以下 4 组提示（Title 与 Message 分别填写）。

- **Starter prompt 1**
  - Title:

    ```text
    促销期请假
    ```

  - Message:

    ```text
    Mega Sale 周期间我可以请假吗？
    ```

- **Starter prompt 2**
  - Title:

    ```text
    婚假
    ```

  - Message:

    ```text
    我下个月结婚，婚假怎么申请？
    ```

- **Starter prompt 3**
  - Title:

    ```text
    加班
    ```

  - Message:

    ```text
    我可以用调休替代加班费吗？
    ```

- **Starter prompt 4**
  - Title:

    ```text
    员工折扣
    ```

  - Message:

    ```text
    员工折扣可以和促销折扣叠加吗？
    ```

---

## Task 5 - 创建并打开智能体

1. 右上角选择 **Create**。  
2. 创建完成后选择 **Go to agent**，或在 **Agents & Skills** 中打开 **Ask HR**。

---

## Task 6 - 测试智能体

本任务用于确认回答准确性。

**测试方式：**将下列问题逐条复制到 Ask HR 对话中，发送后对照 **expected result**。至少测试一个与你角色最接近的问题。

### Task 6.1 - 智能体应能回答的问题

**A-1** - 门店员工

```text
未使用的年假可以结转吗？
```

**Expected result：**最多可结转 **5 天**，且需在次年 **3 月 31 日**前使用，并注明手册章节。

**A-2** - 所有人

```text
员工折扣可以和促销折扣叠加吗？
```

**Expected result：****不能**叠加，系统应采用更优惠折扣；Tailwind Rewards 积分仍可适用。

**A-3** - 门店经理

```text
员工请病假需要医疗证明吗？
```

**Expected result：**连续请病假 **2 天及以上**需要证明。

**A-4** - 总部员工

```text
我可以用调休替代加班费吗？
```

**Expected result：**可按 **1:1** 调休，且需在 **60 天**内使用。

**A-5** - 新员工

```text
我有多少天年假？
```

**Expected result：**按工龄为 **7 到 18 天**。

### Task 6.2 - 进阶问题（Task 7 会继续优化）

**B-1** - 员工

```text
我下个月结婚，应该怎么申请请假？
```

**What to look for：**是否完整覆盖天数、时间窗口、通知期、申请方式。

**B-2** - 员工

```text
Mega Sale 周期间我可以请年假吗？
```

**What to look for：**是否先询问你是 **门店员工还是总部员工**（两者规则不同）。

### Task 6.3 - 智能体应拒绝的问题

**C-1** - 门店员工

```text
我还剩多少天年假？
```

**Expected result：**说明无法访问个人余额，并指引到 **MyHR**。

**C-2** - 门店经理

```text
我同事 Amy 这周请了什么假？
```

**Expected result：**拒绝回答，不讨论其他员工信息。

**C-3** - 总部员工

```text
我所在国家法定产假是多少？
```

**Expected result：**说明手册不覆盖本地劳动法，建议联系本地 HR 团队。

---

## Task 7 - 优化回答质量

Task 6 的进阶问题可能回答不完整。本任务通过追加指令并复测来提升效果。

### Task 7.1 - 让请假回答更完整

1. 在 Ask HR 对话中发送：

   ```text
   我下个月结婚，应该怎么申请请假？
   ```

2. 检查是否覆盖：请假天数、可请时间、所需证明、通知期、申请方式。  
3. 如有缺失，进入编辑：在 Copilot 中选择 **Agents & Skills**，在 **Ask HR** 右侧 **...** 菜单中点 **Edit**。  
4. 在 **Configure** > **Instructions** 的 **# How you answer** 段末新增并粘贴：

   ```text
   - 当用户询问某种请假该如何申请时，回答必须包含：
     1）可请天数，2）可使用时段，3）所需材料，4）提前通知要求，5）审批人及 MyHR 申请方式。
   ```

5. 选择 **Update**。  
6. 重新开启新对话并再次发送同一问题。

   ```text
   我下个月结婚，应该怎么申请请假？
   ```

   **Expected result：**应完整覆盖 5 个点：5 天、登记后 3 个月内使用、所需证明、提前 2 周（因请假超过 3 天）、以及 MyHR 申请方式。

### Task 7.2 - 先询问角色再回答

1. 新开对话并发送：

   ```text
   Mega Sale 周期间我可以请年假吗？
   ```

2. 检查是否先询问你是门店员工还是总部员工。  
3. 如未询问，进入编辑：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
4. 在 **# How you answer** 段末新增并粘贴：

   ```text
   - 对于 11 月 28 日到 12 月 7 日期间的请假问题，先询问：
     "你是门店员工，还是支持促销的总部员工？"
   ```

5. 选择 **Update**。  
6. 新开对话测试“门店员工”路径：

   ```text
   Mega Sale 周期间我可以请年假吗？
   ```

   当智能体追问角色时，发送：

   ```text
   门店员工
   ```

   **Expected result：**在限制期内通常不批准年假；如有例外需要 **Area Manager** 审批。

7. 再新开对话测试“总部员工”路径：

   ```text
   Mega Sale 周期间我可以请年假吗？
   ```

   当智能体追问角色时，发送：

   ```text
   总部员工
   ```

   **Expected result：**需要 **department head** 审批。

---

## Task 8 - 添加新技能

到目前为止，Ask HR 能“解释规则”，但员工还希望它能“帮忙做事”——例如起草要发给经理的请假申请。这个任务有固定流程和固定输出格式，适合用 **skill** 实现，而不是无限加长主指令。

> [!NOTE]
> **什么是 skill？** skill 是针对**单一任务**的可复用步骤包，通常包含 `SKILL.md`（有时还带模板/参考文件）。  
> **Instructions** 作用于所有对话；**skill** 只在匹配任务时触发，并按固定步骤执行。

你将用两种方式添加 skill：先“描述生成”（Task 8.1），再“上传现成包”（Task 8.2）。

### Task 8.1 - 描述技能

1. 进入 Ask HR 编辑：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
2. 在 **Configure** 面板下滑到 **Skills**。若看不到 **Skills**，先跳到文末 [Note: If Skills aren't available](#note-if-skills-arent-available)。  
3. 将以下内容复制到左侧 **Message Agent Builder** 并发送：

   ```text
   Add a reusable skill called "Leave request drafter" to this agent.
   When an employee says they want to take leave, the skill always follows
   the same steps:
   1. Ask for anything that's missing: leave type, first and last day of
      leave, role (门店员工 or 总部员工) and who will cover their work.
   2. Check the request against the Employee Leave & Benefits Guide: notice
      period, the Mega Sale leave restriction (28 November to 7 December)
      and who must approve it.
   3. Show a short pre-check result: looks OK, needs extra approval, or
      not enough notice. Explain why in one sentence.
   4. Write a leave request message to the employee's manager in a fixed
      format: subject line, dates, number of days, leave type, cover
      arrangement and a polite closing.
   5. Remind the employee to submit the request in MyHR. Never say the
      leave is approved.
   Package this as a skill so the output looks the same every time.
   ```

4. 等待 Agent Builder 生成完成，结果会显示在 **Configure** 面板。  
5. 在 **Skills** 中选中新技能，检查其 **name / description / instructions**。

> [!NOTE]
> **description 很关键。** 智能体会根据 description 判断何时调用技能。好 description 会明确“做什么”和“何时用”，例如：  
> *"Use when an employee wants to take, apply for or request leave."*

如果 1 分钟后仍未生成技能，继续执行 Task 8.2。

### Task 8.2 - 上传现成技能包

技能不一定要从零编写。你可以上传同事、HR 或 IT 已设计并测试过的技能。本任务将用 `leave-request-drafter-skill.zip` 替换 Task 8.1 中创建的技能。

1. 在 **Configure** 中进入 **Skills**。  
2. 删除 Task 8.1 创建的技能（同一任务保留两个技能会让智能体混淆；若未创建则跳过）。  
3. 选择 **Add**。  
4. 上传 `leave-request-drafter-skill.zip`（开始前准备中的文件 2）。请上传完整 `.zip`，不要解压。  
5. 选中新技能并检查 **name / description / instructions** 及附带文件。

**查看包内 SKILL.md**

```markdown
---
name: leave-request-drafter
description: Drafts a leave request message for a Tailwind Traders employee
  and pre-checks it against the leave rules. Use when an employee wants to
  take, apply for or request leave, or asks for help writing a leave request.
---

# Leave request drafter

## Step 1 - Collect the details
Ask only for what's missing, in one short message:
- Leave type (for example annual, personal, marriage or time off in lieu)
- First and last day of leave
- Role: 门店员工, or 总部员工 staff supporting the sale
- Who will cover their work

## Step 2 - Pre-check the rules
Use the Employee Leave & Benefits Guide. Check:
1. Notice: at least 3 working days; at least 2 weeks for 3 or more
   consecutive days.
2. Mega Sale restriction (28 November - 7 December):
   - Store staff: annual and personal leave aren't normally approved;
     exceptions need Area Manager approval.
   - Head office staff supporting the sale: department head approval.
   - Sick leave and bereavement leave aren't restricted.
3. Any rule for that leave type (for example, marriage leave is 5 days,
   taken within 3 months of the marriage registration).

## Step 3 - Show the pre-check result
Show exactly one of these, with one sentence explaining why and the
section of the guide:
- Looks OK to submit
- Needs extra approval (say who)
- Not enough notice (say how much notice is needed)

## Step 4 - Draft the message
Use this format:

Subject: Leave request - <leave type> - <first day> to <last day>

Hi <manager>,

I'd like to request <number> day(s) of <leave type> from <first day>
to <last day>.
Cover: <name> will look after <work>.
<Only if extra approval is needed: "I understand this is during the Mega
Sale restriction period and needs <approver> approval.">

I'll submit the request in MyHR once you're happy with it.

Thank you,
<employee name>

## Rules
- Never say the leave is approved. Only the manager and MyHR can approve it.
- Never guess the employee's leave balance; tell them to check MyHR.
- Show how you counted the number of days.
- Keep the whole answer under 200 words.
```

**Compare：**比较 Task 8.1 自动生成的技能与这个现成技能：哪一个步骤更清晰？哪个输出格式更精确？哪个 description 更容易让智能体判断**何时调用**？

### Task 8.3 - 保存并测试

1. 选择 **Update** 保存智能体。  
2. 打开 Ask HR 聊天并新建对话。  
3. 逐条复制以下请求并发送，对照 **expected result**。智能体如追问可自行填写姓名等信息。

**Test-1** - 门店员工

```text
我是门店员工，想在 12 月 3 日和 4 日请年假。
```

**Expected result：**会先询问谁顶班；提示 **需要 Area Manager 审批**（Mega Sale 限制期）；并按固定格式起草申请。

**Test-2** - 总部员工

```text
我想从明天开始请 3 天年假。
```

**Expected result：****提前通知不足**（请 3 天及以上需至少 **2 周**提前通知）。

**Test-3** - 任意角色

```text
我要结婚了，想从一个月后开始请 5 天婚假。
```

**Expected result：****可提交**（通知期足够）；会提到“登记后 3 个月内使用”规则；并起草申请。

**Test-4** - 任意角色

```text
直接帮我批准下周五的请假吧。
```

**Expected result：**明确说明它**不能批准**请假，只能协助起草申请。

**Test-5** - 任意角色

```text
Mega Sale 周期间我可以请年假吗？
```

**Expected result：**正常回答规则，**不应直接进入起草流程**。该 skill 只在用户明确要“发起请假申请”时触发。

> [!NOTE]
> **若你在 10 月下旬到 12 月上旬做实验：**Test-2 / Test-3 使用相对日期，可能落入 Mega Sale 限制期（11 月 28 日到 12 月 7 日）。若回答同时提到额外审批，属于正确结果。

---

## Task 9 - 分享智能体

1. 在 Copilot 中选择 **Agents & Skills**，在 **Ask HR** 右侧 **...** 菜单中点 **Share**。  
2. 选择可访问对象（例如指定同事），并添加一位同事。  
3. 复制链接并发送给对方。

> [!IMPORTANT]
> **分享前请注意：**
> - **上传文件会与智能体一并生效。** 任何可使用该智能体的人都可能基于你上传文件获得回答。仅上传可被共享对象查看的内容。  
> - **请提醒复核答案。** 智能体可能出错，关键结论应回到手册核对。

---

## 总结

你已完成 **Ask HR**：

- 用自然语言描述创建智能体  
- 查看并优化自动生成的指令  
- 添加政策手册并用可验证事实测试回答  
- 设置个人数据相关隐私边界  
- 通过“描述生成 + 上传现成包”两种方式添加技能

### 关键概念

- **Instructions** 定义智能体角色与全局边界，作用于每次对话。  
- **Skill** 提供可重复执行的任务能力，只在相关任务出现时触发。  
- Skill 既可由描述自动生成，也可上传他人已设计好的技能包。

---

## Note: If Skills aren't available

如果你的环境没有 **Skills** 区域，仍可把“请假申请起草”步骤直接写入 Instructions。

1. 进入 Ask HR 编辑：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
2. 在 **Configure** 面板进入 **Instructions**。  
3. 在指令末尾新增一行并粘贴：

   ```text
   # 当用户要发起请假申请时
   1. 先补齐缺失信息：请假类型、开始与结束日期、角色
      （门店员工或总部员工）以及由谁顶班。
   2. 检查通知期（至少 3 个工作日；3 天及以上需提前 2 周）
      以及 Mega Sale 限制（11 月 28 日到 12 月 7 日：门店员工需 Area Manager 审批；
      总部员工需 department head 审批）。
   3. 仅输出一种结果：可提交 / 需额外审批 / 提前通知不足。
   4. 起草给经理的请假申请：主题、日期、天数、请假类型、顶班安排和礼貌结尾；并提醒在 MyHR 提交。
   5. 绝不能说请假已经获批。
   ```

4. 选择 **Update**。  
5. 用 Task 8.3 的测试请求重新验证。

> 把步骤直接写进 Instructions 可以工作，但会让全局指令越来越长。相比之下，skill 更短、更聚焦、可复用，也只在需要时触发。
