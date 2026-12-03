---
title: 以 Microsoft 365 Copilot 建立自己的智慧體
lang: zh-Hant
---

# 以 Microsoft 365 Copilot 建立自己的智慧體

[English](../index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 MS-4019 實作 Lab 首頁](../../zh-tw/index.md)

歡迎！在這組實作 Lab 中，你會為虛構的健康與美容零售商 Tailwind Traders 建立 AI 智慧體。

> [!NOTE]
> 本 Retail 軌道的 Session 1 與 Session 2 內容複製自 [kristenchan/Agent-Retail](https://github.com/kristenchan/Agent-Retail) 的 commit [`8ff3780634b7e776f39360eb6f8904806a47b842`](https://github.com/kristenchan/Agent-Retail/commit/8ff3780634b7e776f39360eb6f8904806a47b842)。本 repo 已取得原作者授權；內部 Markdown 連結已配合 GitHub 與未來 Jekyll 網站調整，原始 Session 1 與 Session 2 二進位教材逐位元保持不變。
>
> **Session 0 - Prebuilt Agents** 是本 repo 為 MS-4019 M02 學習目標新增的原創延伸內容。它採用獨立的 Retail 情境與新產生的資產，不會取代或修改上方授權的 Session 1 與 Session 2。

- **Session 0 - Prebuilt Agents：**使用虛構的 Tailwind Traders Retail 任務練習 Analyst、Researcher、Prompt Coach、Idea Coach 與 Writing Coach。
- **Session 1 - Agent Builder：**不需撰寫程式，即可建立可回答問題、分析資料，並能以 skill 擴充的智慧體。
- **Session 2 - Copilot Studio：**建立能收集資訊、套用規則並執行動作的流程型智慧體。

## 開始前準備

| 你需要 | Session 0 | Session 1 | Session 2 |
|---|---|---|---|
| 可存取 Microsoft 365 Copilot Chat 的工作帳號 | ✅ | ✅ | ✅ |
| 可使用 Lab 所需的內建 Agent（可用性依授權、功能推出進度與管理員原則而定） | ✅ | – | – |
| 可使用 Microsoft 365 Copilot 的 **Agent Builder** | – | ✅ | – |
| 可使用 **Copilot Studio**，且在可建立內容的環境中工作（例如開發人員環境） | – | – | ✅ |
| 下載各 Lab 頁面列出的虛構檔案 | ✅ | ✅ | ✅ |
| 內建 **Analyst** Agent（需 Microsoft 365 Copilot 授權） | Analyst Lab | 選用 | – |
| Outlook 信箱（僅選用的電子郵件步驟需要） | – | – | 選用 |

---

## Lab 情境

Tailwind Traders 同時經營實體門市與線上商店。在每年 **Mega Sale Week（12 月 1–7 日）**期間，人資、門市營運、採購與商品企劃、行銷、客服與財務團隊都需要更快取得答案並維持一致執行。

### 關於 Tailwind Traders

Tailwind Traders 是一家經營實體門市與線上商店的健康與美容零售商，商品涵蓋保養品、彩妝、個人清潔、健康與保健商品，以及自有品牌系列。

顧客可在線上或門市購物，其中許多人也是 Tailwind Rewards 會員。

每次門市購物體驗背後，都有多個團隊共同合作：

| 團隊 | 工作內容 |
|---|---|
| Store Operations（門市營運） | 管理日常門市作業：陳列、結帳、庫存與現場客服 |
| Trading & Merchandising（採購與商品企劃） | 選品、規劃庫存並與供應商設計促銷 |
| Marketing（行銷） | 規劃活動、社群媒體與會員溝通 |
| Customer Service（客服） | 回答各管道的顧客問題與申訴 |
| HR（人力資源） | 處理人力配置、請假、福利與訓練 |
| Finance（財務） | 追蹤銷售、毛利與促銷成效 |

### 活動：Mega Sale Week

每年 12 月 1–7 日，Tailwind Traders 都會舉辦 7 天的全店特賣 **Mega Sale Week**（虛構）。活動包含全店折扣、Tailwind Rewards 雙倍點數與限量組合。這些 Lab 可在任何時間操作：日期每年重複，沒有 Lab 依賴特定年份。

對公司而言，這是一年最忙的時段。所有團隊必須同時投入，而且每個人都有問題：

- **Store Operations：**「展示陳列要在什麼時候前完成？」
- **Trading & Merchandising：**「哪些商品不適用折扣？」
- **Marketing、Customer Service：**「會員能在特價上再使用電子優惠券嗎？」
- **Finance：**「第一天的銷售表現如何？」
- **所有人：**「我能在特賣期間休年假嗎？」

這讓 Mega Sale Week 成為觀察 AI 智慧體如何協助工作的理想情境。

> [!IMPORTANT]
> **Tailwind Traders** 是本 Lab 使用的模擬公司。所有政策、人員、數字與資料均為虛構，僅供訓練使用。

請直接從下方 **依 Session 分類的 Lab** 選擇繁體中文實作頁。

每個 Lab 頁面的標題正下方都有三語切換選項。

## 依 Session 分類的 Lab

### Session 0 - Prebuilt Agents

| Agent | Retail 情境 | Lab |
|---|---|---|
| Analyst | 分析 360 筆 Tailwind Rewards 問卷、取貨延遲與通路滿意度 | [開啟](../session-0-analyst/zh-tw/index.md) |
| Researcher | 依虛構內部資料與外部趨勢研究，產出附引用的 Mega Sale 全通路整備簡報 | [開啟](../session-0-researcher/zh-tw/index.md) |
| Prompt Coach | 將模糊的門市營運需求改寫成可重複使用且可驗證的提示 | [開啟](../session-0-prompt-coach/zh-tw/index.md) |
| Idea Coach | 壓力測試白金會員預售與兩小時取貨提案 | [開啟](../session-0-idea-coach/zh-tw/index.md) |
| Writing Coach | 修訂門市經理公告與 Tailwind Rewards 會員預告 | [開啟](../session-0-writing-coach/zh-tw/index.md) |

每個 Session 0 頁面都包含 Agent 不可用時的備援步驟。

---

### Session 1 - Agent Builder（Ask HR）

- [前往 Lab](../session-1-ask-hr/zh-tw/index.md)

**情境**

HR 每天約有 20% 的時間在回答相同的請假問題。答案分散在一份很長的人資指南中，而且部分規則會依員工是在門市還是總部而不同。員工在送交 MyHR（公司的人資系統）前，也需要協助撰寫請假申請。

Mega Sale Week 前後問題更集中，HR 會聽到來自各部門的相同提問：

- 我可以在特賣期間請假嗎？
- 我可以選擇補休，不領加班費嗎？
- 我可以在特價商品上使用員工折扣嗎？

**為什麼需要這個 Agent？**

建立 Ask HR，讓它依人資指南回答請假與福利問題，並協助員工依規則準備請假申請。

- **適用對象：**所有員工，包括門市人員、門市經理與總部團隊
- **使用資料：**Employee Leave & Benefits Guide
- **功能：**
  - 回答請假與福利問題，並指出指南中的章節
  - 規則不同時，詢問使用者是在門市還是總部工作
  - 起草請假申請並依規則檢查
- **帶來的改變：**員工可隨時在數秒內取得答案，HR 減少重複回答，請假申請第一次就更符合規則。

---

### Session 1 - Agent Builder（Sale Performance Analyst）

- [前往 Lab](../session-1-sale-performance-analyst/zh-tw/index.md)

**情境**

每間門市的銷售紀錄都集中在一份試算表中。銷售分析師每天早上約花一小時，將資料整理成管理階層銷售摘要。

Mega Sale Week 期間工作量更大，所有人每天都希望從資料中迅速取得答案：

- 最佳銷售日與熱門商品
- 庫存不足的門市
- 每日上午提供給管理階層的快速摘要

**為什麼需要這個 Agent？**

建立 Sale Performance Analyst，依 Tailwind Traders 的商業規則分析 Mega Sale 銷售資料，並產出固定格式的每日快報。

- **適用對象：**Finance、Trading & Merchandising、Store Operations、Marketing 與 Management
- **使用資料：**Mega Sale 銷售資料（每列對應一個商品、門市與日期的 Excel 檔）
- **功能：**
  - 依 Tailwind Traders 規則回答銷售、商品與門市問題（例如低庫存定義為少於 20 件）
  - 使用程式碼計算每個數字並繪製圖表
  - 以固定格式產出管理階層每日快報
- **帶來的改變：**所有人都能依公司規則取得經計算而非估計的答案，管理階層每天收到相同版型的快報。

Microsoft 365 Copilot 已內建 Analyst。此 Lab 會用同一份檔案進行三種分析（內建 Analyst、自訂 Sale Performance Analyst，以及加上每日快報 skill 的自訂 Agent），再判斷各工具最適合的工作。

---

### Session 2 - Copilot Studio（Ask HR）

- [前往 Lab](../session-2-ask-hr/zh-tw/index.md)

**情境**

員工仍會重複詢問相同的請假與福利問題，HR 也持續投入大量時間處理。Mega Sale Week 期間，提問量增加，政策檢查也更講求時效。

**為什麼要在 Session 2 建立這個 Agent？**

在 Copilot Studio 建立 Leave Pre-check 流程，讓 Agent 以固定順序收集請假資訊、套用日期計算與商業規則，並在正式送出前產生一致的預檢結果。

- **適用對象：**正在準備請假申請的員工，以及審核合規申請的 HR 團隊
- **使用資料：**Employee Leave & Benefits Guide 與 Copilot Studio 的結構化決策邏輯
- **功能：**
  - 以引導式流程收集請假申請資訊
  - 套用規則檢查（包含時間與政策條件）
  - 產出一致的預檢結果
- **帶來的改變：**減少不完整或不符合政策的申請進入 HR，員工在正式送出前也能取得清楚指引。

---

### Session 2 - Copilot Studio（Mega Sale Assistant）

- [前往 Lab](../session-2-mega-sale-assistant/zh-tw/index.md)

**情境**

總部 Store Operations 團隊每天約回答門市 50 個電話或 Teams 問題。答案散布在一份手冊、門市指南與 FAQ 中，門市必須打電話或傳訊息等待總部回覆。

Mega Sale Week 期間，問題量會增加為三倍：

- 展示陳列何時要完成？
- 哪些商品不適用折扣？
- 可以在特價上再使用優惠券嗎？

**為什麼需要這個 Agent？**

建立 Mega Sale Assistant，讓它依官方特賣文件回答問題，並為門市問題提供逐步處理程序。

- **適用對象：**參與 Mega Sale Week 的所有人，包括門市團隊、門市經理，以及 Store Operations、Trading & Merchandising、Marketing、Finance、Customer Service 等總部團隊
- **使用資料：**Mega Sale Playbook、Store Execution Guide 與 Mega Sale FAQ
- **功能：**
  - 回答特賣問題並指出來源文件
  - 為門市問題提供逐步處理程序：現在該做什麼、由誰核准、何時升級
  - 文件沒有答案時，明確說明並建議詢問對象
- **帶來的改變：**所有團隊有單一詢問入口，總部減少重複電話與訊息，每間門市都能用相同方式處理問題。
