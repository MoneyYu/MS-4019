---
layout: default
title: Session 1 - Sale Performance Analyst（繁體中文）
lang: zh-Hant
---

# Session 1 - Sale Performance Analyst（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 Retail Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（一家模擬的健康與美容零售商）中完成本實驗。

> Tailwind Traders 是虛構公司。請先閱讀[公司簡介](../../zh-tw/index.md)。

本實驗會用同一份銷售資料做三輪分析：

1. **Round 1：**使用 Microsoft 365 Copilot 內建的 **Analyst**
2. **Round 2：**建立你自己的 **Sale Performance Analyst**，並寫入 Tailwind Traders 業務規則
3. **Round 3：**為你的智慧體新增 **skill（技能）**，生成固定格式的每日快報

最後你會對比三輪結果，判斷每種方式適合什麼情境。

- **工具：**Microsoft 365 Copilot 中的 Analyst 與 Agent Builder
- **預計時間：**60-75 分鐘
- **難度：**入門到中級，不需要寫程式

你將學會如何：

- 用 Analyst 分析 Excel 檔案
- 建立可穩定執行業務規則的智慧體
- 透過 skill 固定輸出格式
- 對比速度、一致性與設定成本

---

## 開始前準備

開始前請逐項確認。點選檔名可下載，建議儲存到容易找到的位置（例如桌面）。

> 所有檔案均為**虛構內容**，僅用於培訓。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | 可存取 **Microsoft 365 Copilot Chat** 的工作帳號 | 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，確認可進入 **Copilot** |
| [ ] | **Analyst** 權限 | 在 Copilot 的 **Agents** 中確認可見 **Analyst**。Analyst 需要 Microsoft 365 Copilot 許可證，且可能有每月使用上限。 |
| [ ] | **Agent Builder** 權限 | 在 Copilot 中確認可見 **Agents & Skills** > **New agent** |
| [ ] | 檔案 1（Excel）：[`Mega-Sale-Sales-Data.xlsx`](Mega-Sale-Sales-Data.xlsx) | 三輪都會使用的銷售資料。列包括 Date、Store Code、Region、Category、Product、Units Sold、Sales Amount、Stock Remaining |
| [ ] | 檔案 2（技能包，.zip）：[`daily-flash-report-skill.zip`](daily-flash-report-skill.zip) | Task 5 使用的現成技能包。**不要解壓。** |

---

## 情境

在 Mega Sale 季，每天早上 Tailwind Traders 的銷售分析員大約要花 **1 小時**，從一份 Excel 資料中整理管理層摘要。

到了 **Mega Sale Week（12 月 1 日到 7 日）**，需求更高，團隊會不斷提問：

- “哪一天和哪個品類表現最好？”
- “哪些產品快要缺貨？”
- “能不能每天都輸出同一版式的快報？”

Microsoft 365 Copilot 已經有 **Analyst**，但 Tailwind Traders 也希望有一個懂公司規則的自訂智慧體。

**你的任務：**

1. 用內建 **Analyst** 跑同樣 3 個問題
2. 建立 **Sale Performance Analyst**
3. 新增 **daily flash report skill**
4. 對比結果並決定各情境該用哪種方式

---

## Task 1 - 先理解資料與測試問題

在問 AI 之前，先理解資料和業務規則。

### Task 1.1 - 檢視資料檔案

1. 在 Excel 中開啟 `Mega-Sale-Sales-Data.xlsx`。
2. 檢視這些列：

   | 列名 | 含義 |
   |---|---|
   | **Date** | 促銷日（12 月 1-7 日） |
   | **Store Code** | 門店編號（例如 S03） |
   | **Region** | 門店所屬區域 |
   | **Category** | 產品品類（例如 Skincare） |
   | **Product** | 產品名稱 |
   | **Units Sold** | 當天銷售件數 |
   | **Sales Amount** | 當天銷售額（折扣後） |
   | **Stock Remaining** | 當天結束時剩餘庫存 |

3. 確認資料中**沒有**成本和毛利欄位。

### Task 1.2 - 記錄業務規則

Round 2 與 Round 3 都要使用這些規則：

- **Low stock** 定義為 **少於 20 件**
- 庫存類問題使用資料中的**最新日期**
- 給管理層的摘要要先給**結論**

### Task 1.3 - 準備 3 個測試問題

三輪都使用同樣的 3 個問題：

**Q1**

```text
促銷期間哪一天和哪個品類表現最好？
```

**Q2**

```text
哪些產品有缺貨風險？
```

**Q3**

```text
請為管理團隊總結 Mega Sale 的銷售表現。
```

### Task 1.4 - 準備對比表

複製下表到你的筆記或文件中，後續逐步填寫：

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| 數字是否正確 | | | |
| Q2 是否使用 low-stock 規則（<20） | | | |
| Q3 是否先給結論 | | | |
| 回覆速度 | | | |
| 設定成本 | | | |
| 輸出一致性 | | | |

---

## Task 2 - Round 1：使用內建 Analyst

### Task 2.1 - 開啟 Analyst 並上傳檔案

1. 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 並進入 **Copilot**。
2. 在 **Agents** 中開啟 **Analyst**。
3. 在聊天中上傳 `Mega-Sale-Sales-Data.xlsx`。

### Task 2.2 - 傳送 3 個問題

1. 傳送 Q1：

   ```text
   促銷期間哪一天和哪個品類表現最好？
   ```

2. 傳送 Q2：

   ```text
   哪些產品有缺貨風險？
   ```

3. 傳送 Q3：

   ```text
   請為管理團隊總結 Mega Sale 的銷售表現。
   ```

4. 填寫對比表中的 **Round 1** 列。

**觀察重點：**

- Analyst 推理完整，但通常更慢
- 如果你不明確給規則，Q2 可能不會使用 Tailwind Traders 的 low-stock 定義
- Q3 的輸出格式在不同對話裡可能變化
- 下次換人使用時，仍需重新上傳檔案並說明規則

---

## Task 3 - Round 2：建立 Sale Performance Analyst

這一輪沿用 Session 1 Ask HR 的改寫邏輯：

1. 先在 **Message Agent Builder** 裡描述智慧體
2. 再到 **Configure** 中審閱和強化指令

### Task 3.1 - 開啟 Agent Builder

1. 在 Copilot 中選擇 **Agents & Skills** > **New agent**。

### Task 3.2 - 描述智慧體

1. 複製併傳送到 **Message Agent Builder**：

   ```text
   建立一個名為“Sale Performance Analyst”的智慧體。
   它用於分析我的 Mega Sale Week 銷售 Excel 資料。
   所有數字和圖表都必須用程式碼計算，不允許估算。
   回答格式要求：先用一句話給結論，再給關鍵數字，
   最後給最多 3 條“這意味著什麼”。
   它必須執行以下規則：
   - Low stock 定義為少於 20 件。
   - 庫存問題必須使用資料中的最新日期。
   - 如果資料中沒有成本或毛利，必須明確寫“資料中沒有”。
   語氣要清晰、務實，適合業務使用者閱讀。
   ```

### Task 3.3 - 強化生成後的 Instructions

1. 在 **Configure** 開啟 **Instructions**。
2. 將內容替換為：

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

### Task 3.4 - 新增知識與 Starter prompts

1. 在 **Knowledge** 上傳 `Mega-Sale-Sales-Data.xlsx`。
2. 在 **Starter prompts** 新增：

- **Starter prompt 1**
  - Title:

    ```text
    Best day and category
    ```

  - Message:

    ```text
    促銷期間哪一天和哪個品類表現最好？
    ```

- **Starter prompt 2**
  - Title:

    ```text
    Low stock check
    ```

  - Message:

    ```text
    哪些產品有缺貨風險？
    ```

- **Starter prompt 3**
  - Title:

    ```text
    Management summary
    ```

  - Message:

    ```text
    請為管理團隊總結 Mega Sale 的銷售表現。
    ```

3. 選擇 **Create**。

---

## Task 4 - Round 2：測試你的智慧體

### Task 4.1 - 傳送同樣 3 個問題

1. 傳送 Q1。
   - **Expected result：**最佳日期是 **12 月 1 日**，最佳品類是 **Skincare**。
2. 傳送 Q2。
   - **Expected result：**使用 low-stock 規則 **< 20 件**。
3. 傳送 Q3。
   - **Expected result：**先結論，再關鍵數字，再“這意味著什麼”。
4. 填寫對比表中的 **Round 2** 列。

### Task 4.2 - 手工校驗一個數字

1. 在 Excel 裡篩選 `Date = 1 December`，檢視 `Sales Amount` 總額。
2. 在智慧體裡傳送：

   ```text
   12 月 1 日的總銷售額是多少？
   ```

3. 和 Excel 對比。如有差異，再傳送：

   ```text
   請展示你用於計算的程式碼。
   ```

---

## Task 5 - Round 3：新增 daily flash report skill

管理層希望每天看到同一結構的快報，這正是 skill 適合的情境。

### Task 5.1 - 上傳技能包

1. 開啟 **Agents & Skills**。
2. 在 **Sale Performance Analyst** 右側點 **...** > **Edit**。
3. 在 **Skills** 中點 **Add**。
4. 上傳 `daily-flash-report-skill.zip`（不要解壓）。
5. 檢查 skill 的 `name`、`description` 和模板檔案。
6. 點 **Update**。

### Task 5.2 - 測試技能

逐條傳送並核對結果：

**Test-1**

```text
請生成 12 月 2 日的 flash report。
```

**Expected result：**使用模板結構，幷包含按品類統計的圖表。

**Test-2**

```text
請生成 12 月 5 日的 flash report。
```

**Expected result：**和 Test-1 結構一致；low-stock 仍按 `< 20` 判斷。

**Test-3**

```text
請生成最新日期的 flash report。
```

**Expected result：**使用資料中的最新日期，並明確說明用了哪一天。

**Test-4**

```text
促銷期間哪一天和哪個品類表現最好？
```

**Expected result：**返回普通分析回答（Q1），而不是 flash report 模板。

然後再傳送一次 Q3，並填寫 **Round 3** 列。

---

## Task 6 - 對比並做決策

檢視你的對比表，並回答：

- 什麼情境用內建 **Analyst**？
- 什麼情境用自訂 **Sale Performance Analyst**？
- 什麼情境用 **agent + skill**？

常見結論：

- **Analyst：**適合一次性、深度、陌生資料分析
- **自訂 agent：**適合同一資料、重複問題、固定規則
- **agent + skill：**適合必須固定格式的重複輸出（例如每日快報）

---

## 總結

你已經完成三輪同資料、同問題對比：

- 使用了內建 **Analyst**
- 構建了帶業務規則的 **Sale Performance Analyst**
- 新增了 **daily flash report skill**
- 對比了正確性、一致性、速度和設定成本

### 關鍵結論

Analyst 擅長通用分析；當組織需要共享規則與穩定輸出時，自訂 agent + skill 更適合。

---

## Note: If Analyst isn't available

如果你的租戶暫時沒有 Analyst，可按以下參考行為填寫 Round 1：

- Q1 通常會識別 **12 月 1 日** 和 **Skincare**
- Q2 可能使用通用風險定義，不一定是 `< 20`
- Q3 通常較詳細，但結構可能變化

按此完成 Round 1 後，繼續做 Round 2 和 Round 3。

## Note: If Skills aren't available

如果環境裡沒有 **Skills**，可把 daily flash report 步驟直接寫進 **Instructions**：

```text
When asked for a daily flash report:
1. Confirm report date. If missing, use the latest date in the data.
2. Use code for all numbers.
3. Compare with previous day when applicable.
4. Output in fixed sections: Headline, Key numbers, Top 5 products,
   Low-stock alert (<20), and Actions for today.
5. If data is missing, say "Not in the data".
```


