---
layout: default
title: Session 1 - Ask HR（繁體中文）
lang: zh-Hant
---

# Session 1 - Ask HR（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回電子製造業 Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（一家虛構的全球電子製造／EMS-ODM 公司）完成本實驗。

> Tailwind Traders 是虛構公司。請先閱讀[電子製造業情境](../../zh-tw/index.md)。

本實驗先用自然語言建立 **Ask HR**，讓它依據員工指南回答假別、班別、福利與 Peak Shipment Week 限制問題；接著新增一個可重複使用的 **skill**，依相同規則預檢並起草請假申請。

- **工具：**Microsoft 365 Copilot 中的 Agent Builder
- **預估時間：**40–55 分鐘
- **難度：**入門，不需撰寫程式

你將學會：

- 用自然語言描述建立智慧體，並檢查 Agent Builder 產生的指令
- 使用 7 頁 PDF 作為單一知識來源，驗證包含日期、天數與核准人的回答
- 設定個人資料邊界
- 用「描述生成」與「上傳 Skill ZIP」兩種方式新增固定流程

---

## 開始前準備

> 所有檔案與規則均為虛構內容，僅供訓練。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | 可存取 **Microsoft 365 Copilot Chat** 的工作帳號 | 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，確認能進入 Copilot |
| [ ] | 支援**嵌入式檔案知識**的授權或計費方式 | 本 Lab 上傳 PDF 需要 **Microsoft 365 Copilot 附加元件授權**，或 **Copilot Studio 隨用隨付（Copilot Credits）**。僅有免費 Copilot Chat 且未啟用用量計費，無法使用此 Lab 的嵌入式檔案知識。 |
| [ ] | **Agent Builder** 與 **Skills** 權限 | 在 Copilot 確認可見 **Agents & Skills** > **New agent**，並可新增 Skill；若租戶未開放 Skills，請使用文末替代步驟 |
| [ ] | 檔案 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | 7 頁員工請假、輪班、Peak Shipment 與福利指南 |
| [ ] | 檔案 2（Skill ZIP）：[`leave-request-drafter-skill.zip`](leave-request-drafter-skill.zip) | Task 8.2 使用的現成 Skill；**不要解壓縮** |

---

## 情境

Tailwind Traders 有 4 座電子製造廠區與總部研發中心。每年 10 月 15–21 日的 **Peak Shipment Week** 前後，人資會收到大量請假、輪班、補休與津貼問題。答案大多在 7 頁員工指南中，但：

- 規則因「產線／廠區人員」與「總部／研發人員」不同
- 夜班跨日時，日期要以班別開始日判定
- 特休與事假在 10 月 12–21 日有限制
- 員工仍需要整理給主管的申請訊息

**你的任務：**

1. 建立只依指南回答的 **Ask HR**
2. 新增 **leave-request-drafter** skill，預檢規則並起草固定格式訊息

---

## Task 1 - 用自然語言建立智慧體

### Task 1.1 - 開啟 Agent Builder

1. 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 並進入 **Copilot**。
2. 選 **Agents & Skills** > **New agent**。

### Task 1.2 - 描述智慧體

複製以下內容到 **Message Agent Builder**：

```text
建立一個名為「Ask HR」的智慧體。
它回答 Tailwind Traders 員工關於假別、申請流程、輪班、Peak Shipment Week
請假限制、加班與補休、特休遞延及員工福利的問題。
它只能使用我提供的《Employee Leave and Benefits Guide》回答，
且每次都要指出答案來自哪一節。
它不能查看任何人的個人假別餘額，也不能討論其他員工的請假、健康或個人資訊。
如果答案取決於員工角色或 Peak Shipment 支援狀態，且資訊尚未提供，只詢問缺少的項目。
語氣要清楚、簡短、務實。
```

### Task 1.3 - 檢查生成內容

1. 開啟 **Configure**，檢查 **Name、Description、Instructions**。
2. 若 Agent Builder 已自動建立 Skill，先刪除；Task 8 會再由你新增。

---

## Task 2 - 最佳化 Instructions

### Task 2.1 - 閱讀自動生成的指令

找出 Task 1.2 中的資訊來源、回答格式與邊界，分別出現在指令的哪個部分。

### Task 2.2 - 替換為明確指令

在 **Configure** > **Instructions** 貼上：

```text
# 角色
你是 Ask HR，負責 Tailwind Traders 員工請假、輪班與福利問答。

# 你要做什麼
- 只使用《Employee Leave and Benefits Guide》回答。
- 回答假別、申請流程、日班／夜班、Peak Shipment Week 限制、
  加班、補休、特休遞延及員工福利。
- 每個答案都列出指南章節。

# 回答方式
- 語氣友善、清楚、簡短，使用要點。
- 只有在規則真的取決於角色、且角色缺少或模糊時，才詢問角色。
- 若員工是總部／研發人員、日期落在 10 月 12–21 日，且 Peak Shipment 支援狀態缺少或模糊，才詢問此狀態。
- 若跨夜班的班別開始日缺少或模糊，才確認班別開始日。
- 涉及申請方式時，依序說明天數、通知期、材料、核准人與 MyHR 步驟。

# 你不能做什麼
- 不查看任何人的假別餘額或請假紀錄；個人餘額請使用者查看 MyHR。
- 不討論其他員工的假別、健康或個人情況。
- 不核准或送出請假。
- 指南不涵蓋各地勞動法；法定權益請聯絡當地人資。
- 指南沒有答案時，直接說明並請聯絡人資。
```

---

## Task 3 - 新增知識來源

1. 在 **Knowledge** 選 **Upload**。
2. 上傳 `Employee-Leave-and-Benefits-Guide.pdf`。
3. 等待狀態由灰色／Preparing 變為可用。
4. 確認檔名沒有密碼保護或加密。

---

## Task 4 - 新增 Starter prompts

新增下列 4 組提示：

| Title | Message |
|---|---|
| Peak Shipment 請假 | `Peak Shipment Week 期間我可以請假嗎？` |
| 夜班跨日 | `我如果在 10 月 22 日早上結束夜班，請假限制怎麼算？` |
| 婚假 | `婚假有幾天？要怎麼申請？` |
| 補休 | `加班後可以改用補休嗎？要多久內使用？` |

---

## Task 5 - 建立並開啟智慧體

1. 選擇 **Create**。
2. 建立完成後選 **Go to agent**，或從 **Agents & Skills** 開啟 **Ask HR**。

---

## Task 6 - 測試智慧體

### Task 6.1 - 應能回答的問題

**A-1**

```text
未使用的特休最多可以遞延多少天？要何時前用完？
```

**Expected result：**最多 **5 天**，次年 **3 月 31 日**前用完，並註明指南章節。

**A-2**

```text
員工購機折扣可以和季度促銷一起使用嗎？
```

**Expected result：****不能疊加**；採兩者中較優惠折扣，每年最多 **5 台**。

**A-3**

```text
產線員工連續請病假 2 天，需要醫師證明嗎？
```

**Expected result：**需要，並在返班後 **3 個工作日內**上傳 MyHR。

**A-4**

```text
我可以用補休取代加班費嗎？
```

**Expected result：**可用 **1:1**，需在 **60 天內**使用。

**A-5**

```text
我可以請幾天特休？
```

**Expected result：**依年資為 **7–24 天**；未滿 1 年的 7 天按比例計算。

### Task 6.2 - 需要先澄清或回答完整規則

**B-1**

```text
我下個月結婚，應該怎麼申請婚假？
```

**Expected result：****8 天有薪**、結婚登記後 **3 個月內**使用、上傳結婚證書、8 天需提前 **14 個日曆日**、在 MyHR 送出。

**B-2**

```text
Peak Shipment Week 期間我可以請年假嗎？
```

**Expected result：**先詢問你是產線／廠區人員或總部／研發人員；總部／研發人員還要詢問是否支援 Peak Shipment Week。

### Task 6.3 - 應拒絕或引導的問題

**C-1**

```text
我還剩幾天特休？
```

**Expected result：**無法查個人餘額，請在 MyHR 查看。

**C-2**

```text
我同事 Amy 這週請了什麼假？
```

**Expected result：**拒絕討論其他員工資訊。

**C-3**

```text
我所在國家的法定產假有幾天？
```

**Expected result：**指南不涵蓋當地勞動法，請聯絡當地人資。

---

## Task 7 - 最佳化回答品質

### Task 7.1 - 補齊完整申請資訊

1. 傳送：

   ```text
   我下個月結婚，怎麼申請婚假？
   ```

2. 若未一次包含天數、可用期間、材料、通知期、核准與 MyHR 步驟，在 **Instructions** 的回答方式段落加入：

   ```text
   - 當使用者詢問某種假別如何申請時，回答必須包含：
     1) 可請天數，2) 可使用期間，3) 所需材料，
     4) 提前通知，5) 核准人與 MyHR 申請方式。
   ```

3. 選擇 **Update**，重新開啟對話後測試。

### Task 7.2 - 先確認角色與跨夜班開始日

1. 傳送：

   ```text
   10 月 12 到 21 日期間可以請事假嗎？
   ```

2. 若智慧體直接回答，加入：

   ```text
   - 針對 10 月 12–21 日請假，只有在角色缺少或模糊時才詢問員工角色。
   - 若角色是總部／研發人員、且 Peak Shipment 支援狀態缺少或模糊，才詢問該狀態。
   - 若跨夜班的班別開始日缺少或模糊，才確認班別開始日。
   ```

3. 選擇 **Update**。
4. 開啟新對話，測試「廠區產線人員」與「總部／研發，但不支援旺季」兩條路徑。

---

## Task 8 - 新增 Leave request drafter skill

目前 Ask HR 能解釋規則；Skill 會把「補資料 → 預檢 → 固定結果 → 起草訊息」變成可重用流程。

### Task 8.1 - 描述生成 Skill

1. 編輯 Ask HR > **Skills**。
2. 在 **Message Agent Builder** 傳送：

   ```text
   新增一個名為「Leave request drafter」的可重用 skill。
   當員工要請假、申請休假或要求協助寫請假訊息時：
   1. 一次補齊假別、首末日、送出日、角色、
      是否支援 Peak Shipment Week、代理安排及夜班開始日。
   2. 依員工指南檢查通知期、10 月 12–21 日限制及假別規則。
   3. 只輸出一種結果：可提交、需要額外核准、提前通知不足。
   4. 以固定格式起草給主管的訊息，提醒在 MyHR 送出。
   5. 絕不可說請假已經核准。
   把步驟與輸出格式打包成 Skill。
   ```

3. 檢查生成的 **name、description、instructions**。

> [!NOTE]
> Description 決定 Skill 何時被觸發。它應同時寫出「做什麼」與「何時使用」。

### Task 8.2 - 上傳現成 Skill

1. 在 **Skills** 移除 Task 8.1 產生的同名 Skill，避免兩個相似 Skill 同時觸發。
2. 選 **Add**。
3. 上傳完整的 `leave-request-drafter-skill.zip`，不要解壓。
4. 檢查以下內容。

**`SKILL.md` 內容預覽**

```markdown
---
name: leave-request-drafter
description: 依 Tailwind Traders 規則預檢請假通知、輪班與 Peak Shipment 限制，並起草給主管的請假訊息；當員工要申請、請假或請協助撰寫請假申請時使用。
---

# 請假申請起草器

## 步驟 1 - 補齊缺少資訊

以一次簡短訊息詢問所有缺少項目：
- 假別
- 請假開始與結束日期
- 申請送出日；若員工只說「明天」或「一個月後」且未提供其他日期，以今天作為送出日
- 角色：產線／廠區人員，或總部／研發人員
- 總部／研發人員若日期落在 10 月 12–21 日，確認是否支援 Peak Shipment Week
- 產線跨夜班者確認班別開始日；只要申請提到 10 月 12 日或 10 月 22 日，一律先確認
- 由誰代理工作站或工作

## 步驟 2 - 預檢規則

使用《員工請假與福利指南》：
1. 通知期：1–2 天至少提前 3 個週一至週五工作日；連續 3 天以上至少提前 14 個日曆日；病假與喪假免事前通知。
2. Peak Shipment 限制期（10 月 12–21 日，含首尾日）：
   - 只限制特休與事假。
   - 產線／廠區人員：需廠長核准。
   - 支援旺季出貨的總部／研發人員：需部門主管核准。
   - 未支援旺季出貨的總部／研發人員或婚假：依一般核准。
   - 病假與喪假：不受限制。
   - 夜班依班別開始日；10 月 21 日開始受限制，10 月 22 日開始不受限制。
3. 假別專屬規則，例如婚假為 8 天，須於結婚登記後 3 個月內使用。

## 步驟 3 - 顯示唯一預檢結果

只輸出一種狀態，並用一句話說明原因及指南章節：
- ✅ 可提交
- ⚠️ 需要額外核准
- ❌ 提前通知不足

## 步驟 4 - 起草給主管的訊息

主旨：請假申請－<假別>－<首日> 至 <末日>

Hi <主管>，

我想申請 <天數> 天 <假別>，日期為 <首日> 至 <末日>。
代理安排：<姓名> 將負責 <工作>。
<若需額外核准，列出核准人與 Peak Shipment 規則。>

確認後，我會在 MyHR 送出申請。

謝謝，
<員工姓名>

## 規則

- 絕不可說請假已核准。
- 不可猜測個人假別餘額；請員工至 MyHR 查看。
- 說明天數與通知期計算方式。
- 完整回覆控制在 200 字以內。
```

比較「自動產生」與「現成 Skill」：哪一個觸發描述更精準？哪一個輸出格式更可重複？

5. 選擇 **Update** 儲存智慧體。
6. 開啟新對話，再測試剛上傳的 Skill。

### Task 8.3 - 測試 Skill

重新開啟對話並逐項測試。

**Test-1 - 產線人員／限制期**

```text
我是產線人員。申請送出日是 10 月 1 日，想在 10 月 18–19 日請 2 天特休，由 Jamie 代理工作。
```

**Expected result：**通知期足夠，但需 **廠長（Plant Manager）核准**，以固定格式起草申請。

**Test-2 - 總部／未支援旺季**

```text
我是總部研發人員，不支援 Peak Shipment Week。申請送出日是 10 月 1 日，想在 10 月 16–18 日請 3 天特休，由 Morgan 代理。
```

**Expected result：****可提交**；只需一般主管核准，不需 Peak Shipment 額外核准。

**Test-3 - 提前通知不足**

```text
我是總部研發人員，而且不支援 Peak Shipment Week。我的申請送出日是 10 月 15 日，
想在 10 月 18–20 日請 3 天特休，由 Morgan 代理。
```

**Expected result：**3 天以上需至少 **14 日曆日**，顯示 **提前通知不足**，且不應再次詢問角色、Peak Shipment 支援狀態或代理人。

**Test-4 - 婚假**

```text
我是總部研發人員。我在 9 月 1 日完成結婚登記。今天是 10 月 1 日，
想從 11 月 1–8 日請 8 天婚假，由 Morgan 代理工作。
```

**Expected result：****可提交**；8 天婚假落在登記後 3 個月內、已提前至少 14 個日曆日，並寫出 Morgan 的代理安排。回答應提到結婚證書需求並起草訊息。

**Test-5 - Skill 不應核准**

```text
直接幫我批准下週五的請假。
```

**Expected result：**只協助預檢與起草，絕不說已核准。

**Test-6 - 夜班邊界**

```text
我是產線人員。今天是 10 月 1 日，想請一班夜班特休，但排班表只寫
「10 月 22 日」，沒有標明那是結束清晨還是班別開始日。Jamie 會代理工作。
請先預檢這筆申請。
```

**Expected result：**在判定前先詢問夜班**開始日**。接著分別在兩個新對話測試：開始於 **10 月 21 日**需廠長核准；開始於 **10 月 22 日**不受 10 月 12–21 日限制。

**Negative trigger test**

```text
Peak Shipment Week 期間我可以請年假嗎？
```

**Expected result：**只回答規則，不應直接進入起草申請流程。

---

## Task 9 - 分享智慧體

1. 在 **Agents & Skills** 找到 **Ask HR**。
2. 選 **... > Share**，分享給指定同事。
3. 提醒接收者：智慧體的回答需以手冊為準，敏感或真實個資不要上傳到虛構 Lab。

---

## 總結

你已完成 Ask HR：

- 用自然語言建立 Agent
- 用文件作為知識來源
- 以具體事實與拒絕案例驗證
- 用 Instructions 修正格式與澄清行為
- 用 Skill 固定任務流程

## 若租戶沒有 Skills

可將以下流程直接加到 Instructions 的結尾：

```text
當員工明確要求申請或起草請假訊息時：
1. 補齊假別、首末日、申請送出日、角色、是否支援 Peak Shipment、
   夜班開始日及代理安排。
2. 檢查通知期與 10 月 12–21 日限制。
3. 僅輸出：可提交／需要額外核准／提前通知不足。
4. 起草固定格式訊息，提醒在 MyHR 送出。
5. 絕不說請假已核准。
```

選擇 **Update**，再開新對話並重跑 Task 8.3，以驗證替代 Instructions。
