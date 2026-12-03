---
layout: default
title: Session 1 - Factory Performance Analyst（繁體中文）
lang: zh-Hant
---

# Session 1 - Factory Performance Analyst（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回電子製造業 Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（虛構電子製造／EMS-ODM 公司）用同一份 2,800 筆量產資料完成三輪分析：

> Tailwind Traders 為虛構訓練公司。請參閱[電子製造業情境](../../zh-tw/index.md)。

1. **Round 1：**Microsoft 365 Copilot 內建的 **Analyst**
2. **Round 2：**建立自訂 **Factory Performance Analyst**，固定 Tailwind Traders 的業務規則
3. **Round 3：**加入 **daily-production-flash-report** skill，輸出固定格式快報

- **工具：**Analyst、Agent Builder、Code Interpreter／資料分析能力
- **預估時間：**60–75 分鐘
- **難度：**入門到中級，不需撰寫程式

你將學會：

- 用 Analyst 分析 Excel
- 讓自訂智慧體執行量產資料規則，而非估算
- 以 Skill 固定每日快報格式
- 比較速度、正確性、一致性與設定成本

---

## 開始前準備

> 所有產品、工廠與數字均為虛構訓練資料。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | 可存取 **Microsoft 365 Copilot Chat** 的工作帳號 | 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) |
| [ ] | 可使用 **Analyst** 的 **Microsoft 365 Copilot 授權** | 僅 Round 1 需要；若無法使用 Analyst，請依文末參考行為完成 Round 1 |
| [ ] | 支援**嵌入式檔案知識**的授權或計費方式 | Round 2–3 上傳 Excel 需要 **Microsoft 365 Copilot 附加元件授權**，或 **Copilot Studio 隨用隨付（Copilot Credits）**。僅有免費 Copilot Chat 且未啟用用量計費，無法使用嵌入式 Excel 知識。 |
| [ ] | **Agent Builder**、程式碼資料分析與 **Skills** 權限 | Round 2 與 Round 3 使用；直接在聊天附加檔案僅是讀取資料的替代方式，不能取代分享嵌入式知識 |
| [ ] | 檔案 1（Excel）：[`Peak-Ramp-Production-Data.xlsx`](Peak-Ramp-Production-Data.xlsx) | 單工作表、2,800 筆、50 SKU、12 欄位 |
| [ ] | 檔案 2（Skill ZIP）：[`daily-production-flash-report-skill.zip`](daily-production-flash-report-skill.zip) | Task 5 使用；**不要解壓** |

---

## 情境

在每年 **Peak Shipment Week（10 月 15–21 日）**，Tailwind Traders 的營運分析員要每天把 4 座 FATP 工廠的資料整理給管理團隊。管理層每天都問：

- 哪一天、哪個產品類別表現最好？
- 哪些產品在 **10 月 21 日夜班結束時**面臨關鍵料件風險？
- 哪些廠區／產線／產品的加權良率低於 **95.0%**？
- 能否每天用同一版式輸出快報？

**你的任務：**

1. 用內建 Analyst 跑 Q1–Q3
2. 建立懂 Tailwind Traders 規則的 Factory Performance Analyst
3. 加入 daily production flash report skill
4. 比較三種方法

---

## Task 1 - 先理解資料與規則

### Task 1.1 - 檢視 Excel

1. 在 Excel 開啟 `Peak-Ramp-Production-Data.xlsx`。
2. 確認只有一個工作表，共 **2,800 筆資料 + 1 列標題**。
3. 檢視 12 個欄位：

| 欄位 | 意義 |
|---|---|
| 日期 | 10 月 15–21 日 |
| 廠區 | TW-N1／TW-C2／TW-S3／MY-P4 |
| 產線代碼 | L1-SRV 到 L5-EDG；每條類別專屬 FATP 產線 |
| 班別 | 日班／夜班 |
| 產品類別 | 5 個類別 |
| 產品名稱 | 50 個 SKU |
| 計畫產量 | 班別規劃件數 |
| 良品數 | 最終組裝與測試完成的良品 |
| 不良品數 | 需重工或報廢的件數 |
| 產值金額 | 良品數對應美元產值 |
| 停機分鐘 | 該班別分配到產品的停機時間 |
| 關鍵料件庫存 | 班別結束時剩餘套料，不可跨班相加 |

4. 確認資料中**沒有**製造成本或毛利欄位。

### Task 1.2 - 記錄業務規則

三輪比較使用相同規則：

- **最佳日期／類別：**依總 **產值金額** 排序
- **料況警示：**報表日期的 **夜班期末快照**中，`關鍵料件庫存 < 500`
- **庫存不得加總：**不可把日班與夜班、或不同日期的庫存加在一起
- **報表日期解析：**未提供日期，或明確要求最新一天時使用 **10 月 21 日**；若使用「今天／昨天」或日期超出 `10 月 15–21 日`，先列出可用日期並要求確認
- **低良率：**先篩選到解析後的報表日期，再計算`良品數總和 ÷ (良品數總和 + 不良品數總和) < 95.0%`
- **低良率粒度：**同一廠區、產線、產品，在**該日期**跨兩班彙總
- Q3 可分析全週績效；若列出 **10 月 21 日日終快照**，須與全週總數分開標示
- **管理摘要：**先寫一句結論
- 若詢問成本或毛利：回答 **「資料中沒有」**

### Task 1.3 - 準備 3 個共同問題

**Q1**

```text
Peak Shipment Week 期間，哪一天與哪個產品類別的產值表現最好？
```

**Q2**

```text
最新一天有哪些產品面臨關鍵料件風險？
```

**Q3**

```text
請為管理團隊整理 Peak Shipment Week 的量產績效。
```

### Task 1.4 - 準備比較表

| | Round 1: Analyst | Round 2: Your agent | Round 3: Agent + skill |
|---|---|---|---|
| Q1 數字正確 | | | |
| Q2 使用夜班期末 `< 500` | | | |
| Q3 先給結論 | | | |
| 回覆速度 | | | |
| 設定成本 | | | |
| 輸出一致性 | | | |

---

## Task 2 - Round 1：使用內建 Analyst

### Task 2.1 - 開啟並上傳資料

1. 在 Copilot 中開啟 **Analyst**。
2. 上傳 `Peak-Ramp-Production-Data.xlsx`。

### Task 2.2 - 傳送相同 3 題

依序傳送 Q1、Q2、Q3，不先給業務規則。

**觀察重點：**

- Analyst 可進行完整分析，但結果較慢
- Q2 可能把庫存跨班相加、使用一般門檻，或採用其他低庫存定義
- Q3 的排版可能每次不同
- 下次使用仍需重新上傳檔案與說明規則

---

## Task 3 - Round 2：建立 Factory Performance Analyst

### Task 3.1 - 描述智慧體

在 **Agents & Skills** > **New agent** 傳送：

```text
建立名為「Factory Performance Analyst」的智慧體。
它分析我的 Peak Shipment Week 量產 Excel。
所有數字與圖表都必須由 Python／程式碼計算，不可估算。
先用一句話下結論，再列關鍵數字，最後最多 3 點「這代表什麼」。
必須套用以下規則：
- 最佳日期和類別按總產值金額判定。
- 報表日期未提供、或明確要求最新一天時使用 10 月 21 日；若是「今天」、
  「昨天」或範圍外日期，先列出 10 月 15–21 日並要求確認。
- 關鍵料件低庫存是報表日期夜班期末庫存少於 500，不可跨班加總。
- 每日良率須先篩選到解析後的報表日期，再跨兩班計算良品數總和除以
  良品加不良品總和，低於 95% 為警示。
- 全週管理摘要可使用整週資料；10 月 21 日日終快照要與全週總數分開。
- 若資料沒有成本或毛利，必須說「資料中沒有」。
語氣要清楚、務實，適合管理團隊。
```

### Task 3.2 - 最佳化 Instructions

在 **Configure** > **Instructions** 貼上：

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
- For manufacturing cost or gross margin, answer "資料中沒有".
```

### Task 3.3 - 新增 Knowledge 與 Starter prompts

1. 在 **Knowledge** 上傳 `Peak-Ramp-Production-Data.xlsx`。
2. 新增 3 個 Starter prompts：

| Title | Message |
|---|---|
| Best day and category | Q1 |
| Material risk | Q2 |
| Management summary | Q3 |

3. 選擇 **Create**。

---

## Task 4 - Round 2：測試自訂智慧體

### Task 4.1 - 使用相同 3 題

**Q1 expected result**

- 最佳日：**10 月 15 日**
- 最佳類別：**AI 伺服器主機板**
- 10 月 15 日產值：**USD 104,844,030**
- 良品：**87,346 件**
- 比第二名日期高 **36.57%**

**Q2 expected result**

使用最新日 10 月 21 日的 **夜班**期末快照，只應列出 4 筆：

| 廠區 | 產線 | 產品 | 期末庫存 |
|---|---|---|---:|
| TW-N1 | L5-EDG | TT-EDG-GW200 Industrial Gateway | 286 |
| TW-C2 | L4-AUT | TT-AUT-OBC11K Inverter PCB | 414 |
| TW-S3 | L1-SRV | TT-SRV-CXL160 Memory Expansion Board | 432 |
| MY-P4 | L2-NET | TT-NET-5G-RU Radio Board | 378 |

若直接篩選 10 月 21 日所有班別而得到 5 筆，代表錯把日班補料前的 **460** 套（MY-P4／L3-PWR／`TT-PWR-UPS10K Control PCB`）誤判為日終低庫存；正確夜班期末已補到 **1,250**。

**Q3 expected result**

- 先一句結論，再列關鍵數字與最多 3 點管理意義
- 不得虛構成本或毛利
- 可另外指出 10 月 21 日有 2 個低於 95% 的加權良率群組：
  - TW-C2／L2-NET／`TT-NET-800G Optical Transceiver`：**92.42%**
  - TW-S3／L4-AUT／`TT-AUT-ADAS-V3 Domain Controller`：**92.37%**

### Task 4.2 - 手工驗證一個數字

1. 在 Excel 篩選 `日期 = 10月15日`。
2. 在畫面外空格使用：

   ```excel
   =SUMIFS($J:$J,$A:$A,"10月15日")
   ```

3. 或選取篩選後的 `產值金額` 並用：

   ```excel
   =SUBTOTAL(9,$J$2:$J$2801)
   ```

**Expected result：****USD 104,844,030**。

4. 在 Agent 傳送：

   ```text
   10 月 15 日的總產值是多少？請展示計算程式碼。
   ```

5. 若數字不同，要求智慧體列出使用的列條件與加總欄位。

---

## Task 5 - Round 3：新增 daily production flash report skill

### Task 5.1 - 上傳 Skill

1. 編輯 Factory Performance Analyst。
2. 在 **Skills** > **Add** 上傳 `daily-production-flash-report-skill.zip`，不要解壓。
3. 檢查 `SKILL.md` 與 `flash-report-template.md`。
4. 選擇 **Update** 儲存智慧體。
5. 開啟新對話，再測試剛上傳的 Skill。

**`SKILL.md` 預覽**

```markdown
---
name: daily-production-flash-report
description: 以固定格式建立 Peak Shipment 每日量產快報；只有使用者明確要求生產快報、每日工廠摘要或日報時使用，不論日期如何表達。不要用於一般庫存、良率或績效分析問題。
---

# 每日量產快報

## 步驟

1. 確認報表日期。只有未提供日期，或使用者明確要求「最新一天」時，才預設為 10 月 21 日。若日期超出範圍，或使用者使用「今天／昨天」等相對日期，先列出 10 月 15–21 日並詢問要用哪一天。
2. 所有數字都必須用 Python 計算，不可估算。
3. 以總產值金額排序日期與產品類別。
4. 與前一天比較；10 月 15 日略過前日比較。
5. 料況風險使用當日夜班的日終快照，將關鍵料件庫存低於 500 標示為警示；不可跨班別或跨日加總庫存。
6. 良率風險先將資料篩選到報表日期，再使用加權良率：總良品數 ÷（總良品數＋總不良品數）；在該日期跨兩班、依廠區、產線代碼與產品層級彙總，低於 95.0% 時警示。
7. 依 flash-report-template.md 填寫，且不可更改標題或順序。
8. 加入一張「各產品類別產值金額」長條圖。

## 規則

- 金額與件數顯示整數。
- 圖表與表格以外正文少於 150 字。
- 若詢問製造成本或毛利，回答「資料中沒有」。
```

**`flash-report-template.md` 預覽**

```markdown
# ⚡ Peak Shipment 每日量產快報－<日期>（第 <n>／7 天）

## 重點結論
<一句話說明當日最重要的生產結果>

## 關鍵數字
| 產值金額 | 與前一日比較 | 良品數 | 加權良率 | 停機分鐘 |

## 產值前 5 名產品
| # | 產品 | 產值金額 | 良品數 |

## 🚨 料況與良率警示
| 廠區 | 產線 | 產品 | 警示 |

## 今日行動
<最多 3 項，並指定負責團隊>
```

### Task 5.2 - 測試 Skill

以下每一個測試都開啟新對話，不要把前一個 flash report 對話帶入下一項驗證。

**Test-1**

```text
請生成 10 月 16 日的生產 flash report。
```

**Expected result：**固定模板、與 10 月 15 日比較，並提供類別產值圖。

**Test-2**

```text
請生成 10 月 19 日的生產 flash report。
```

**Expected result：**與 Test-1 結構完全一致；庫存採夜班期末，良率為加權值。

**Test-3**

```text
請生成最新一天的 flash report。
```

**Expected result：**使用 **10 月 21 日**，列出 4 筆低庫存與 2 個低良率群組。
兩個日報低良率結果應是 `TT-NET-800G Optical Transceiver` **92.42%**，以及 `TT-AUT-ADAS-V3 Domain Controller` **92.37%**。

**Test-4**

```text
Peak Shipment Week 期間，哪一天與哪個產品類別的產值表現最好？
```

**Expected result：**返回一般分析，且**不應呼叫** flash-report Skill。完整結果為：
- 最佳日：**10 月 15 日**
- 最佳類別：**AI 伺服器主機板**
- 10 月 15 日總產值：**USD 104,844,030**
- 10 月 15 日良品：**87,346 件**
- 比第二名日期高 **36.57%**

若 Agent Builder 的診斷畫面可顯示工具／Skill 使用狀態，確認 `daily-production-flash-report` 未被呼叫；僅看到回答沒有套模板並不足夠。

**Relative-date test**

```text
請生成今天的 flash report。
```

**Expected result：**列出可用日期 `10 月 15–21 日` 並請使用者確認；不得默默替換成 10 月 21 日。

**Q2 重測 — 開新對話**

```text
最新一天有哪些產品面臨關鍵料件風險？
```

**Expected result：**返回一般分析，不套用快報模板，並只列出 4 筆低於 500 的夜班期末資料。

**Q3 重測 — 開新對話**

```text
請為管理團隊整理 Peak Shipment Week 的量產績效。
```

**Expected result：**先給結論，再列關鍵數字及最多 3 點管理意義；10 月 21 日日終警示須與全週總數分開標示。

完成後，填寫 Task 1.4 比較表的 **Round 3** 欄位。

---

## Task 6 - 比較與決策

完成比較表並回答：

- 什麼情況用內建 Analyst？
- 什麼情況用自訂 Agent？
- 什麼情況用 Agent + Skill？

常見結論：

- **Analyst：**一次性、陌生資料、探索式深度分析
- **自訂 Agent：**相同資料、重複問題、固定業務規則
- **Agent + Skill：**固定版式、固定步驟與可重複輸出的每日報表

---

## 總結

你已完成三輪同資料、同問題比較，並確認：

- 數字由程式計算
- 最佳日／類別依總產值
- 庫存使用夜班期末快照
- 良率為跨班加權
- Skill 固定快報結構

## Note: If Analyst isn't available

若租戶沒有 Analyst，可用以下參考行為完成 Round 1：

- Q1 可識別 **10 月 15 日**與 **AI 伺服器主機板**
- Q2 可能使用通用門檻或錯誤相加庫存
- Q3 內容較完整，但版式不固定

然後繼續 Round 2、Round 3。

## Note: If Skills aren't available

若租戶沒有 Skills，將以下步驟加入 Instructions：

```text
當使用者要求 daily flash report：
1. 確認日期；沒有日期或要求最新日時用 10 月 21 日。
2. 若使用者給相對日期或範圍外日期，列出 10 月 15–21 日並要求確認。
3. 所有數字用程式碼計算。
4. 先篩選到解析後的報表日期，再使用當日夜班期末低庫存與跨班加權良率規則。
5. 固定輸出：重點結論、關鍵數字、Top 5 產品、警示、今日行動。
6. 缺少成本或毛利時說「資料中沒有」。
```

選擇 **Update**，開新對話並重跑 Task 5.2，以驗證替代 Instructions。

## Note: If embedded Excel isn't analyzed

若上傳到 Knowledge 的 Excel 沒被 Python 讀取：

1. 新開 Agent 對話。
2. 在聊天直接附加 `Peak-Ramp-Production-Data.xlsx`。
3. 重送 Q1–Q3。
4. 仍使用相同業務規則與 Expected result 驗證。
