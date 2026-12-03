---
layout: default
title: Session 2 - Mega Sale Assistant（繁體中文）
lang: zh-Hant
---

# Session 2 - Mega Sale Assistant（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 Retail Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（一家模擬的健康與美容零售商）中完成本實驗。

> Tailwind Traders 是虛構公司。請先閱讀[公司簡介](../../zh-tw/index.md)。

在 Session 1 中，Mega Sale Assistant 主要回答促銷政策問題。  
本實驗會把該用例遷移到 **Copilot Studio**，並加入結構化 **Report a store issue** 流程。

這樣智慧體既能做政策問答，也能按固定格式收集門店問題、識別緊急等級併傳送確認郵件。

- **工具：**Microsoft Copilot Studio（standard harness）
- **預估時間：**60-75 分鐘
- **難度：**入門，不需要寫程式（複製貼上公式）

你將學會如何：

- 用 topic 做標準化問題上報
- 用變數和條件分支做緊急程度判斷
- 自動生成報告編號
- 透過 Outlook connector 傳送確認資訊

---

## 開始前準備

開始前請逐項確認。點選檔名可下載，建議儲存到容易找到的位置。

> 所有檔案均為**虛構內容**，僅用於培訓。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | **Copilot Studio** 存取權限 | 開啟 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com) |
| [ ] | 可建立的 **environment** | 使用培訓/開發環境 |
| [ ] | Outlook 信箱（Task 4） | 用於 Office 365 Outlook connector |
| [ ] | 檔案 1（PDF）：[`Mega-Sale-Playbook.pdf`](Mega-Sale-Playbook.pdf) | 促銷規則與政策 |
| [ ] | 檔案 2（Word）：[`Store-Execution-Guide.docx`](Store-Execution-Guide.docx) | 門店執行流程 |
| [ ] | 檔案 3（Word）：[`Mega-Sale-FAQ.docx`](Mega-Sale-FAQ.docx) | 常見問題 |

---

## 情境

Mega Sale 期間，Store Operations 會收到大量門店問題。  
這些問題來自電話、聊天等不同渠道，格式不統一，經常缺關鍵資訊。

這會導致兩件事：

1. 需要反覆追問補資料
2. 影響價格的緊急問題無法優先處理

Tailwind Traders 需要一個既能答政策、又能標準化收集問題並分級的助手。

---

## Task 1 - 建立 Mega Sale Assistant

### Task 1.1 - 建立智慧體

1. 開啟 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)。
2. 確認 environment 正確。
3. 選擇 **Agent**（或 **Agents**）> **New agent** > **Agent (Standard)**。
4. 填寫：

   - Name:

     ```text
     Mega Sale Assistant
     ```

   - Schema name:

     ```text
     lab_megasale
     ```

5. 點選 **Create**。

### Task 1.2 - 配置 description 與 instructions

在 **Overview** > **Details** > **Edit** 中設定：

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

6. 點選 **Save**。

### Task 1.3 - 新增知識並快速測試

1. 開啟 **Knowledge**。
2. 上傳：
   - `Mega-Sale-Playbook.pdf`
   - `Store-Execution-Guide.docx`
   - `Mega-Sale-FAQ.docx`
3. 在測試面板傳送：

   ```text
   Which items are excluded from the sale discount?
   ```

**Expected result：**返回排除商品，並依據知識檔案回答。

---

## Task 2 - 建立 topic：Report a store issue

### Task 2.1 - 建立 topic 基本資訊

1. 開啟 **Topics** > **Add a topic** > **From blank**。
2. 設定：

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

3. 新增 **Send a message**：

   ```text
   I can help you report a store issue. I need 4 quick details.
   ```

### Task 2.2 - 新增 4 個問題節點

1. 問題 1：

   - Text:

     ```text
     What is your store code? (for example, S012)
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     StoreCode
     ```

2. 問題 2：

   - Text:

     ```text
     What type of issue is it?
     ```

   - Identify：**Multiple choice options**
   - 選項：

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

3. 問題 3：

   - Text:

     ```text
     Which product is affected? Enter product name, or type N/A.
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     ProductName
     ```

4. 問題 4：

   - Text:

     ```text
     Please describe the issue in one or two sentences.
     ```

   - Identify：**User's entire response**
   - Variable:

     ```text
     IssueDetails
     ```

> 如果多選題後自動生成了 Condition 節點，請先刪除，Task 3 再自行加入規則。

---

## Task 3 - 新增分級邏輯與總結輸出

### Task 3.1 - 生成報告編號

新增 **Set a variable value**：

- Variable：`ReportID`
- Formula：

  ```text
  "MS-" & Text(Now(), "mmdd-hhmmss")
  ```

### Task 3.2 - 判斷優先順序

1. 先初始化變數：

   - Variable：`Priority`
   - Value：

     ```text
     ""
     ```

2. 新增條件：

- 如果 `IssueType = Price label error` 或 `Discount not applied at checkout`：
  - 設定 `Priority`：

    ```text
    Urgent
    ```

  - 傳送訊息：

    ```text
    This issue is URGENT because it affects the price customers pay.
    ```

- All other conditions：
  - 設定 `Priority`：

    ```text
    Standard
    ```

### Task 3.3 - 輸出報告摘要

新增 **Send a message**：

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

## Task 4 - 傳送確認郵件

### Task 4.1 - 新增 Outlook 工具

1. 開啟 **Tools** > **Add a tool**。
2. 新增 connector：**Office 365 Outlook** > **Send an email (V2)**。
3. 如需授權則建立連線。
4. 將工具使用方式設定為 **Only when referenced by topics or agents**。
5. 儲存。

### Task 4.2 - 建立全域性郵件變數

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

### Task 4.3 - 呼叫 Send an email (V2)

設定輸入：

- **To** -> `System.User.Email`
- **Subject** -> `Global.EmailSubject`
- **Body** -> `Global.EmailBody`

然後傳送確認訊息：

```text
A confirmation email has been sent. Keep your Report ID for follow-up.
```

---

## Task 5 - 端到端測試

1. 先測試知識問答：

   ```text
   When is the store display deadline?
   ```

2. 啟動問題上報：

   ```text
   I need to report a store issue
   ```

3. 測試緊急路徑：
   - Store code: `S012`
   - Issue type: `Discount not applied at checkout`
   - Product: `HydraGlow Hydrating Toner 200ml`
   - Details: `The discount is not applied at checkout.`

4. 再測試標準路徑：
   - Issue type: `Out of stock`

檢查結果：

- 價格類問題應為 **Urgent**
- 非價格類問題應為 **Standard**
- 能生成 `ReportID`
- 郵件內容欄位完整

---

## 總結

你已經完成 Mega Sale Assistant 的結構化問題上報流程：

- 知識驅動問答
- 標準化問題採集
- 優先順序分流
- 郵件通知交接

### 關鍵結論

當業務需要固定步驟、必填欄位與穩定路由結果時，應優先使用 Copilot Studio topic。

---

## Note: If Outlook connector isn't available

如果 Office 365 Outlook 被策略阻止：

1. 跳過 Task 4。
2. 保留聊天中的摘要輸出。
3. 在結尾補充：

```text
Please copy this report and send it to the Mega Sale project mailbox.
```

