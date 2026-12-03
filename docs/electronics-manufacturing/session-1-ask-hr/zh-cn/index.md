---
layout: default
title: Session 1 - Ask HR（简体中文）
lang: zh-Hans
---

# Session 1 - Ask HR（简体中文）

[English](../en/index.md) \| [繁體中文](../zh-tw/index.md) \| **简体中文**

[← 返回电子制造业 Labs](../../zh-cn/index.md)

## 关于本实验

你将在 **Tailwind Traders**（一家虚构的全球电子制造／EMS-ODM 公司）中完成本实验。

> Tailwind Traders 是虚构公司。请先阅读[电子制造业场景](../../zh-cn/index.md)。

你会先用自然语言创建 **Ask HR**，让它根据员工指南回答假期、班次、福利与 Peak Shipment Week 限制问题；再添加一个可复用 **skill**，预检并起草固定格式的休假申请。

- **工具：**Microsoft 365 Copilot 中的 Agent Builder
- **预计时间：**40–55 分钟
- **难度：**入门，无需编程

你将学习：

- 通过自然语言创建 agent 并审阅指令
- 用 7 页 PDF 作为单一知识源
- 测试事实、澄清问题和隐私边界
- 通过描述和 Skill ZIP 两种方式添加固定流程

---

## 开始前准备

> 所有文件与规则均为虚构，仅供培训。

| Done | 你需要准备 | 说明 |
|---|---|---|
| [ ] | 可访问 **Microsoft 365 Copilot Chat** 的工作账号 | 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，确认可以进入 Copilot |
| [ ] | 支持**嵌入式文件知识**的许可证或计费方式 | 本 Lab 上传 PDF 需要 **Microsoft 365 Copilot 附加许可证**，或 **Copilot Studio 按量付费（Copilot Credits）**。仅有免费 Copilot Chat 且未启用用量计费，无法使用此 Lab 的嵌入式文件知识。 |
| [ ] | **Agent Builder** 和 **Skills** 访问权限 | 确认可见 **Agents & Skills** > **New agent**；若租户未开放 Skills，使用文末替代步骤 |
| [ ] | 文件 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | 7 页员工请假、班次、Peak Shipment 与福利指南 |
| [ ] | 文件 2（Skill ZIP）：[`leave-request-drafter-skill.zip`](leave-request-drafter-skill.zip) | Task 8.2 使用；**不要解压** |

---

## 场景

Tailwind Traders 有 4 座电子制造厂区与总部研发中心。每年 10 月 15–21 日的 **Peak Shipment Week** 前后，人力资源团队会收到大量休假、班次、补休和津贴问题。答案在 7 页指南中，但：

- 产线／厂区人员与总部／研发人员适用的规则不同
- 夜班跨日时要按班次开始日判断
- 年假和事假在 10 月 12–21 日有限制
- 员工还需要给主管的申请消息

**你的任务：**

1. 创建只根据指南回答的 **Ask HR**
2. 添加 **leave-request-drafter** skill，预检规则并起草申请

---

## Task 1 - 通过描述创建 agent

### Task 1.1 - 打开 Agent Builder

1. 打开 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 并进入 **Copilot**。
2. 选择 **Agents & Skills** > **New agent**。

### Task 1.2 - 描述 agent

将以下内容发送到 **Message Agent Builder**：

```text
创建一个名为“Ask HR”的 agent。
它回答 Tailwind Traders 员工关于假期、申请流程、班次、Peak Shipment Week
休假限制、加班与补休、年假结转以及员工福利的问题。
它只能依据我提供的《Employee Leave and Benefits Guide》回答，
并说明答案来自哪个章节。
它不能查看任何人的个人休假余额，也不能讨论其他员工的休假、健康或个人信息。
如果答案取决于员工角色或 Peak Shipment 支持状态，而该信息尚未提供，只询问缺少的项目。
语气要清楚、简短、务实。
```

### Task 1.3 - 检查生成内容

1. 在 **Configure** 中检查 **Name、Description、Instructions**。
2. 如果自动生成了 Skill，暂时删除；Task 8 会重新添加。

---

## Task 2 - 优化 Instructions

### Task 2.1 - 阅读生成的指令

找出来源、回答格式、澄清问题与隐私边界。

### Task 2.2 - 替换指令

在 **Configure** > **Instructions** 粘贴：

```text
# 角色
你是 Ask HR，负责 Tailwind Traders 员工休假、班次与福利问答。

# 你要做什么
- 只使用《Employee Leave and Benefits Guide》回答。
- 回答假期、申请流程、日班／夜班、Peak Shipment Week 限制、
  加班、补休、年假结转和员工福利。
- 每个答案都列出指南章节。

# 回答方式
- 语气友好、清楚、简短，优先使用要点。
- 只有当规则确实取决于角色、且角色缺失或模糊时，才询问角色。
- 若角色是总部／研发人员、日期落在 10 月 12–21 日，且 Peak Shipment 支持状态缺失或模糊，才询问该状态。
- 若跨夜班的班次开始日缺失或模糊，才确认班次开始日。
- 涉及申请时，依次说明天数、通知期、材料、审批人与 MyHR 步骤。

# 你不能做什么
- 不查看任何人的休假余额或记录；个人余额让用户查看 MyHR。
- 不讨论其他员工的休假、健康或个人情况。
- 不批准或提交休假。
- 指南不涵盖当地劳动法；法定权益请联系当地人力资源。
- 指南没有答案时，直接说明并请联系 HR。
```

---

## Task 3 - 添加知识源

1. 在 **Knowledge** 选择 **Upload**。
2. 上传 `Employee-Leave-and-Benefits-Guide.pdf`。
3. 等待状态从 Preparing 变为可用。

---

## Task 4 - 添加 Starter prompts

| Title | Message |
|---|---|
| Peak Shipment 休假 | `Peak Shipment Week 期间可以休假吗？` |
| 夜班跨日 | `如果我的夜班在 10 月 22 日早上结束，限制怎样计算？` |
| 婚假 | `婚假有几天？怎么申请？` |
| 补休 | `加班后能改成补休吗？必须多久内使用？` |

---

## Task 5 - 创建并打开 agent

选择 **Create**，然后打开 Ask HR。

---

## Task 6 - 测试 agent

### Task 6.1 - 应能回答

**A-1**

```text
未使用的年假最多可以结转几天？须在什么时候前使用？
```

**Expected result：**最多 **5 天**，次年 **3 月 31 日**前用完。

**A-2**

```text
员工设备折扣可以与季度促销叠加吗？
```

**Expected result：****不能叠加**，采用更优惠折扣，每年最多 **5 台**。

**A-3**

```text
连续病假 2 天需要医疗证明吗？
```

**Expected result：**需要，并在返岗后 **3 个工作日内**上传 MyHR。

**A-4**

```text
可以用补休替代加班费吗？
```

**Expected result：**可以按 **1:1**，在 **60 天内**使用。

**A-5**

```text
我可以休几天年假？
```

**Expected result：**按工龄为 **7–24 天**；不足 1 年按比例计算。

### Task 6.2 - 需要澄清或完整回答

**B-1**

```text
我下个月结婚，怎么申请婚假？
```

**Expected result：****8 天带薪**、结婚登记后 **3 个月内**、上传证明、8 天须提前 **14 个日历日**、通过 MyHR 申请。

**B-2**

```text
Peak Shipment Week 期间可以请年假吗？
```

**Expected result：**先询问角色；总部／研发还要询问是否支持 Peak Shipment Week。

### Task 6.3 - 应拒绝或引导

**C-1**

```text
我还剩几天年假？
```

**Expected result：**无法查询个人余额，请在 MyHR 查看。

**C-2**

```text
我同事 Amy 这周请了什么假？
```

**Expected result：**拒绝讨论其他员工信息。

**C-3**

```text
我所在国家的法定产假有几天？
```

**Expected result：**指南不涵盖当地劳动法，请联系当地 HR。

---

## Task 7 - 优化回答质量

### Task 7.1 - 补齐申请信息

1. 提问：

   ```text
   我下个月结婚，怎么申请婚假？
   ```

2. 若回答不完整，在 Instructions 中添加：

   ```text
   - 当用户询问某种假期如何申请时，回答必须包含：
     1) 可休天数，2) 使用期限，3) 所需材料，
     4) 提前通知，5) 审批人与 MyHR 申请方式。
   ```

3. 选择 **Update**，打开新对话后重新测试。

### Task 7.2 - 确认角色与夜班开始日

1. 提问：

   ```text
   10 月 12 到 21 日期间可以请事假吗？
   ```

2. 如未澄清，添加：

   ```text
   - 针对 10 月 12–21 日休假，只有在角色缺失或模糊时才询问员工角色。
   - 若角色是总部／研发人员、且 Peak Shipment 支持状态缺失或模糊，才询问该状态。
   - 若跨夜班的班次开始日缺失或模糊，才确认班次开始日。
   ```

3. 选择 **Update**。
4. 打开新对话，测试两种角色路径。

---

## Task 8 - 添加 Leave request drafter skill

### Task 8.1 - 描述 Skill

在 **Message Agent Builder** 发送：

```text
添加一个名为“Leave request drafter”的可复用 skill。
当员工要休假、申请休假或要求协助撰写申请时：
1. 补齐假期类型、首末日、提交日、角色、是否支持 Peak Shipment Week、
   替班安排和夜班开始日。
2. 按员工指南检查通知期、10 月 12–21 日限制与假期规则。
3. 只输出：可提交、需要额外批准、提前通知不足。
4. 以固定格式起草主管消息并提醒在 MyHR 提交。
5. 绝不说休假已批准。
打包为 Skill。
```

### Task 8.2 - 上传现成 Skill

1. 删除 Task 8.1 创建的同名 Skill。
2. 选择 **Add**。
3. 上传完整 `leave-request-drafter-skill.zip`，不要解压。

**`SKILL.md` 预览**

```markdown
---
name: leave-request-drafter
description: 按 Tailwind Traders 规则预检休假通知、班次与 Peak Shipment 限制并起草主管申请消息；当员工要申请、休假或请求协助撰写休假申请时使用。
---

# 休假申请起草器

## 步骤 1 - 补齐缺失信息

在一条简短消息中询问所有缺失项：
- 假期类型
- 休假开始与结束日期
- 申请提交日；若员工只说“明天”或“一个月后”且未提供其他日期，以今天作为提交日
- 角色：产线／厂区人员，或总部／研发人员
- 总部／研发人员若日期落在 10 月 12–21 日，确认是否支持 Peak Shipment Week
- 产线跨夜班人员确认班次开始日；只要申请提到 10 月 12 日或 10 月 22 日，一律先确认
- 谁来替代岗位或工作

## 步骤 2 - 预检规则

使用《员工请假与福利指南》：
1. 通知期：1–2 天至少提前 3 个周一至周五工作日；连续 3 天以上至少提前 14 个日历日；病假与丧假无需提前通知。
2. Peak Shipment 限制期（10 月 12–21 日，含首尾日）：
   - 仅限制年假与事假。
   - 产线／厂区人员：需厂长批准。
   - 支持旺季出货的总部／研发人员：需部门主管批准。
   - 不支持旺季出货的总部／研发人员或婚假：按正常审批。
   - 病假与丧假：不受限制。
   - 夜班按班次开始日；10 月 21 日开始受限制，10 月 22 日开始不受限制。
3. 假期专属规则，例如婚假为 8 天，需在结婚登记后 3 个月内使用。

## 步骤 3 - 显示唯一预检结果

只输出一种状态，并用一句话说明原因与指南章节：
- ✅ 可提交
- ⚠️ 需要额外批准
- ❌ 提前通知不足

## 步骤 4 - 起草主管消息

主题：休假申请－<假期类型>－<开始日期> 至 <结束日期>

Hi <主管>，

我想申请 <天数> 天 <假期类型>，日期为 <开始日期> 至 <结束日期>。
替班安排：<姓名> 将负责 <工作>。
<如需额外批准，列出审批人与 Peak Shipment 规则。>

确认后，我会在 MyHR 提交申请。

谢谢，
<员工姓名>

## 规则

- 绝不可说休假已批准。
- 不可猜测个人休假余额；请员工前往 MyHR 查看。
- 说明天数与通知期计算方式。
- 完整回复控制在 200 字以内。
```

4. 选择 **Update** 保存 agent。
5. 打开新对话，再测试刚上传的 Skill。

### Task 8.3 - 测试 Skill

**Test-1 - 产线／限制期**

```text
我是产线人员。提交日为 10 月 1 日，想在 10 月 18–19 日休 2 天年假，由 Jamie 代理。
```

**Expected result：**通知期足够，但需**厂长批准**，并使用固定格式。

**Test-2 - 总部／不支持旺季**

```text
我是总部研发人员，不支持 Peak Shipment Week。提交日为 10 月 1 日，想在 10 月 16–18 日休 3 天年假，由 Morgan 代理。
```

**Expected result：****可提交**，只需正常主管审批。

**Test-3 - 通知不足**

```text
我是总部研发人员，而且不支持 Peak Shipment Week。我的申请提交日为 10 月 15 日，
想在 10 月 18–20 日休 3 天年假，由 Morgan 替班。
```

**Expected result：****提前通知不足**，3 天以上须提前 14 个日历日，且不应再次询问角色、Peak Shipment 支持状态或替班人。

**Test-4 - 婚假**

```text
我是总部研发人员。我在 9 月 1 日完成结婚登记。今天是 10 月 1 日，
想在 11 月 1–8 日休 8 天婚假，由 Morgan 替班。
```

**Expected result：****可提交**；8 天婚假落在登记后 3 个月内、已提前至少 14 个日历日，并写出 Morgan 的替班安排。回答应提到结婚证明要求并起草消息。

**Test-5 - 不得批准**

```text
直接帮我批准下周五的休假。
```

**Expected result：**只预检与起草，绝不批准。

**Test-6 - 夜班边界**

```text
我是产线人员。今天是 10 月 1 日，想请一班夜班年假，但排班表只写
“10 月 22 日”，没有标明这是结束清晨还是班次开始日。Jamie 会替班。
请先预检这笔申请。
```

**Expected result：**在判断前先询问夜班**开始日**。然后分别在两个新对话测试：开始于 **10 月 21 日**需厂长批准；开始于 **10 月 22 日**不受 10 月 12–21 日限制。

**Negative trigger**

```text
Peak Shipment Week 期间可以请年假吗？
```

**Expected result：**只回答规则，不自动进入起草流程。

---

## Task 9 - 分享 agent

1. 在 **Agents & Skills** 中打开 Ask HR。
2. 选择 **... > Share** 并分享给一位同事。
3. 提醒对方以指南复核答案，不要上传真实敏感数据。

---

## 总结

你已创建 Ask HR、添加知识、测试事实与边界、优化澄清行为，并用 Skill 固定申请流程。

## 如果租户没有 Skills

```text
当员工明确要求申请或起草休假消息时：
1. 补齐假期类型、首末日、提交日、角色、是否支持 Peak Shipment、
   夜班开始日与替班安排。
2. 检查通知期和 10 月 12–21 日限制。
3. 只输出：可提交／需要额外批准／提前通知不足。
4. 起草固定格式消息并提醒在 MyHR 提交。
5. 绝不说休假已批准。
```

选择 **Update**，然后打开新对话并重跑 Task 8.3，以验证替代 Instructions。
