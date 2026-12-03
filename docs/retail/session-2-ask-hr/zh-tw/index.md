---
layout: default
title: Session 2 - Ask HR（繁體中文）
lang: zh-Hant
---

# Session 2 - Ask HR（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 Retail Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（一家模擬的健康與美容零售商）中完成本實驗。

> Tailwind Traders 是虛構公司。請先閱讀[公司簡介](../../zh-tw/index.md)。

在 Session 1 中，Ask HR 已經能回答政策問題並草擬請假申請。  
本實驗會把同一用例遷移到 **Copilot Studio**，並加入引導式 **Leave pre-check** 流程。

該流程會收集角色、請假類型與日期，自動檢查規則，再給出可直接使用的預檢結果。

- **工具：**Microsoft Copilot Studio（standard harness）
- **預估時間：**60-75 分鐘
- **難度：**入門到中級，不需要寫程式（複製貼上公式）

你將學會如何：

- 用 topic 搭建固定問答流程
- 用變數儲存答案並做日期計算
- 用條件分支實現多規則判斷
- 透過 Outlook connector 傳送預檢結果

---

## 開始前準備

開始前請逐項確認。點選檔名可下載，建議儲存到容易找到的位置。

> 所有檔案均為**虛構內容**，僅用於培訓。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | **Copilot Studio** 存取權限 | 開啟 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) 並登入 |
| [ ] | 可建立的 **environment** | 在右上角選擇可用環境 |
| [ ] | Outlook 信箱（Task 4） | 用同一帳號使用 Office 365 Outlook connector |
| [ ] | 檔案 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | Ask HR 的知識來源檔案 |

---

## 情境

HR 每天都會重複回答請假問題。到了 Mega Sale 前後，請假請求量更高，因資訊不完整被退回的情況也更多。

Tailwind Traders 希望 Ask HR 同時做到兩件事：

1. 回答政策問題
2. 在員工提交 MyHR 前完成結構化預檢

---

## Task 1 - 在 Copilot Studio 建立 Ask HR

### Task 1.1 - 建立智慧體

1. 開啟 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)。
2. 確認 environment 正確。
3. 選擇 **Agent**（或 **Agents**）> **New agent** > **Agent (Standard)**。
4. 填寫：

   - Name:

     ```text
     Ask HR
     ```

   - Schema name:

     ```text
     lab_askhr
     ```

5. 點選 **Create**。

### Task 1.2 - 配置 description 與 instructions

在 **Overview** > **Details** > **Edit** 中設定：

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

6. 點選 **Save**。

### Task 1.3 - 新增知識並快速測試

1. 開啟 **Knowledge**。
2. 上傳 `Employee-Leave-and-Benefits-Guide.pdf`。
3. 在測試面板傳送：

   ```text
   How many days of marriage leave do I get?
   ```

**Expected result：**返回 **5 days**，並給出來源依據。

---

## Task 2 - 建立 topic：Leave pre-check

### Task 2.1 - 建立 topic 基本資訊

1. 開啟 **Topics** > **Add a topic** > **From blank**。
2. 設定：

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

3. 新增 **Send a message**：

   ```text
   Let's run a leave pre-check before you submit in MyHR. I will ask 4 quick questions.
   ```

### Task 2.2 - 新增 4 個問題節點

1. 問題 1：

   - Text:

     ```text
     What's your role?
     ```

   - Identify：**Multiple choice options**
   - 選項：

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

2. 問題 2：

   - Text:

     ```text
     What type of leave?
     ```

   - Identify：**Multiple choice options**
   - 選項：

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

3. 問題 3：

   - Text:

     ```text
     What's the first day of your leave?
     ```

   - Identify：**Date**
   - Variable:

     ```text
     StartDate
     ```

4. 問題 4：

   - Text:

     ```text
     What's the last day of your leave?
     ```

   - Identify：**Date**
   - Variable:

     ```text
     EndDate
     ```

> 如果多選題後自動生成了 Condition 節點，請先刪除，Task 3 會自己配置規則。

---

## Task 3 - 新增計算與規則判斷

### Task 3.1 - 建立計算變數

按順序新增 **Set a variable value**：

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

### Task 3.2 - 校驗日期先後順序

新增條件：

- 如果 `LeaveDays < 1`，傳送：

  ```text
  The last day is earlier than the first day. Please restart and check your dates.
  ```

- 然後執行 **End current topic**。

### Task 3.3 - 判斷 restriction 結果

1. 先初始化：

   - Variable：`RestrictionResult`
   - Value：

     ```text
     ""
     ```

2. 新增條件分支：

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

### Task 3.4 - 判斷 notice 結果

1. 先初始化：

   - Variable：`NoticeResult`
   - Value：

     ```text
     ""
     ```

2. 新增條件：

- 如果 `LeaveDays >= 3` 且 `NoticeDays >= 0` 且 `NoticeDays < 14`：

  ```text
  Warning: Leave of 3 or more days needs at least 2 weeks notice.
  ```

- All other conditions：

  ```text
  OK: Notice period meets policy.
  ```

### Task 3.5 - 輸出統一結果

新增 **Send a message**：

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

## Task 4 - 傳送結果郵件

### Task 4.1 - 新增 Outlook 工具

1. 開啟 **Tools** > **Add a tool**。
2. 新增 connector：**Office 365 Outlook** > **Send an email (V2)**。
3. 如需授權則建立連線。
4. 將工具使用方式設定為 **Only when referenced by topics or agents**。
5. 儲存。

### Task 4.2 - 建立全域性郵件變數

回到 topic 流程，新增：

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

### Task 4.3 - 呼叫 Send an email (V2)

設定輸入：

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

然後傳送確認訊息：

```text
A pre-check summary email has been sent.
```

---

## Task 5 - 端到端測試

至少測試 3 種情境：

1. **Store staff**，restricted period 內請年假
2. **Head office**，restricted period 內請年假
3. restricted period 內請 **Sick leave**

每次都先傳送：

```text
I want to check my leave
```

檢查以下結果：

- restriction 判斷和審批角色正確
- notice 警示僅在觸發條件下出現
- 輸出後能傳送郵件

---

## 總結

你已經在 Copilot Studio 完成 Ask HR 的結構化預檢流程：

- 固定欄位採集
- 日期計算與規則判斷
- 統一結果輸出
- 透過 Outlook 做可轉發通知

### 關鍵結論

Agent Builder 適合快速原型；當你需要固定流程、校驗、穩定一致輸出時，應使用 Copilot Studio topic。

---

## Note: If Outlook connector isn't available

如果 connector 被策略阻止：

1. 跳過 Task 4。
2. 保留聊天中的預檢結果輸出。
3. 在結尾補充：

```text
Please copy this result and send it to your manager or HR mailbox.
```

