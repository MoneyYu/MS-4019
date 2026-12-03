---
layout: default
title: Session 1 - Ask HR（繁體中文）
lang: zh-Hant
---

# Session 1 - Ask HR（繁體中文）

[English](../en/index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 Retail Labs](../../zh-tw/index.md)

## 關於本實驗

你將在 **Tailwind Traders**（一家模擬的健康與美容零售商）中完成本實驗。

> Tailwind Traders 是虛構公司。請先閱讀[公司簡介](../../zh-tw/index.md)。

在本實驗中，你會先用自然語言描述來建立 **Ask HR** 智慧體，讓它回答員工請假與福利問題；然後再透過 **skill（技能）** 為它新增能力：按規則預檢並起草請假申請。

- **工具：** Microsoft 365 Copilot 中的 Agent Builder
- **預估時間：** 40-55 分鐘
- **難度：** 入門，無需程式設計

你將學會如何：

- 用自然語言描述建立智慧體，並檢視 Agent Builder 自動生成的指令
- 新增政策文件作為知識源，並校驗包含規則與數字的回答
- 設定隱私邊界，避免智慧體討論個人資料或他人資訊
- 透過“描述生成”和“上傳現成包”兩種方式新增技能

---

## 開始前準備

開始實驗前請逐項確認。點選檔名可下載檔案，建議儲存到容易找到的位置（如桌面）。

> 所有檔案均為虛構內容，僅用於培訓。

| Done | 你需要準備 | 說明 |
|---|---|---|
| [ ] | 可存取 **Microsoft 365 Copilot Chat** 的工作帳號 | 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft)，確認可進入 **Copilot** |
| [ ] | Microsoft 365 Copilot 中的 **Agent Builder** 權限 | 在 Copilot 中確認可見 **Agents & Skills** > **New agent** |
| [ ] | 檔案 1（PDF）：[`Employee-Leave-and-Benefits-Guide.pdf`](Employee-Leave-and-Benefits-Guide.pdf) | 智慧體回答依據的人資手冊：請假類型、申請方式、Mega Sale 期間限制、加班與福利 |
| [ ] | 檔案 2（技能包，.zip）：[`leave-request-drafter-skill.zip`](leave-request-drafter-skill.zip) | Task 8.2 用到的現成技能包。**不要解壓縮。** |

---

## 場景

Tailwind Traders 的 HR 團隊每天大約有 **20% 時間**在反覆回答請假問題。答案都在 **Employee Leave & Benefits Guide** 裡，但文件很長，且規則會因崗位與請假類型而不同，因此 HR 常常重複回答同樣問題。

即使員工知道規則，也常需要幫助來**撰寫請假申請**：該寫哪些資訊、提前通知是否足夠、由誰核准。（員工會在公司系統 **MyHR** 檢視餘額並提交請假申請。）

每年 12 月 1 日到 7 日的 **Mega Sale Week** 前後會更忙，這是全年最繁忙時期之一。活動前，門店員工、店長和總部團隊會反覆提問：

- “促銷週期間可以請年假嗎？”
- “促銷周加班後，能否調休？”
- “員工折扣能否和促銷折扣疊加？”

為減輕 HR 重複工作，公司希望先由智慧體處理常見問題，並保持與手冊一致的回答。

**你的任務：**

1. 建立 **Ask HR**，用於回答手冊內的請假與福利問題。  
2. 為其新增一項技能：按規則預檢並起草請假申請。

---

## Task 1 - 透過描述建立智慧體

你無需先填寫複雜表單，只需要描述你想要的智慧體，Agent Builder 就會幫你生成。

### Task 1.1 - 開啟 Agent Builder

1. 開啟 [https://m365.cloud.microsoft](https://m365.cloud.microsoft) 並進入 **Copilot**。  
2. 選擇 **Agents & Skills**，再選擇 **New agent**。

### Task 1.2 - 描述智慧體

1. 複製以下內容，貼上到 **Message Agent Builder** 輸入框並傳送：

   ```text
   建立一個名為“Ask HR”的智慧體。
   它負責回答以下問題：請假類型、請假申請方式、Mega Sale 請假限制期、
   加班與調休、年假結轉，以及員工折扣等福利。
   它只能根據我提供的《Employee Leave & Benefits Guide》回答，
   並說明答案來自哪個章節。
   它不能檢視任何人的請假餘額，也絕不能討論其他員工的請假或個人情況。
   語氣要友好、清晰、簡短。
   ```

### Task 1.3 - 檢查 Agent Builder 自動生成內容

1. 檢視 **Configure** 面板。  
2. 確認 **Name**、**Description**、**Instructions** 已自動填入。  
3. 下滑到 **Skills** 區域。Agent Builder 有時會基於你的描述自動生成 skill，且生成的 **Instructions** 裡可能會提到。如果看到了 skill，請先移除（Task 8 會系統講解如何新增）。如果 **Skills** 為空可跳過。

> [!TIP]
> **Agent Builder 的核心價值**：你用自然語言描述目標，它會生成可執行的智慧體；你隨時都可在 **Configure** 面板中檢視並微調。

---

## Task 2 - 最佳化指令（Instructions）

自動生成的指令通常是個不錯的起點；若想更準確，可以手動改寫。本任務將替換為一版更清晰的指令模板。

### Task 2.1 - 閱讀自動生成的指令

1. 保持在 **Configure** 面板。  
2. 閱讀 **Instructions** 文字，找出它如何對映你在 Task 1.2 的描述。

### Task 2.2 - 替換指令

1. 全選並刪除 **Instructions** 現有內容。  
2. 複製並貼上以下內容到 **Instructions**：

   ```text
   # 角色
   你是 Ask HR，負責請假與福利問答。

   # 你要做什麼
   - 回答請假類型、申請流程、Mega Sale 請假限制期、
     加班與調休、年假結轉及員工福利等問題。
   - 只能使用《Employee Leave & Benefits Guide》作答，並始終標註依據章節。

   # 回答方式
   - 語氣友好、清晰、簡短，優先使用要點列表。
   - 當答案取決於員工角色（門店員工或總部員工）或請假類型時，先提出一個簡短澄清問題。

   # 你不能做什麼
   - 你不能檢視任何人的請假餘額或記錄；涉及個人餘額時請引導使用者去 MyHR 檢視。
   - 絕不討論其他員工的請假、健康或個人情況。
   - 本指南不覆蓋各地勞動法；如涉及法定權益，請建議聯絡當地 HR 團隊。
   - 如果指南沒有答案，請明確說明並建議聯絡 HR。
   ```

> [!TIP]
> 高質量指令通常覆蓋四部分：**Role**（角色）、**What you do**（範圍/來源）、**How you answer**（格式/語氣）、**What you don't do**（邊界）。

---

## Task 3 - 新增知識源

本任務為智慧體新增 HR 手冊作為回答依據。

1. 在 **Configure** 面板進入 **Knowledge**。  
2. 上傳 `Employee-Leave-and-Benefits-Guide.pdf`（開始前準備中的檔案 1）。  
3. 等待上傳完成（上傳期間檔案會顯示灰色）。

---

## Task 4 - 新增啟動提示（Starter prompts）

Starter prompts 是使用者可點選的示例問題。

1. 在 **Configure** 面板進入 **Starter prompts**。  
2. 新增以下 4 組提示（Title 與 Message 分別填寫）。

- **Starter prompt 1**
  - Title:

    ```text
    促銷期請假
    ```

  - Message:

    ```text
    Mega Sale 週期間我可以請假嗎？
    ```

- **Starter prompt 2**
  - Title:

    ```text
    婚假
    ```

  - Message:

    ```text
    我下個月結婚，婚假怎麼申請？
    ```

- **Starter prompt 3**
  - Title:

    ```text
    加班
    ```

  - Message:

    ```text
    我可以用調休替代加班費嗎？
    ```

- **Starter prompt 4**
  - Title:

    ```text
    員工折扣
    ```

  - Message:

    ```text
    員工折扣可以和促銷折扣疊加嗎？
    ```

---

## Task 5 - 建立並開啟智慧體

1. 右上角選擇 **Create**。  
2. 建立完成後選擇 **Go to agent**，或在 **Agents & Skills** 中開啟 **Ask HR**。

---

## Task 6 - 測試智慧體

本任務用於確認回答準確性。

**測試方式：**將下列問題逐條複製到 Ask HR 對話中，傳送後對照 **expected result**。至少測試一個與你角色最接近的問題。

### Task 6.1 - 智慧體應能回答的問題

**A-1** - 門店員工

```text
未使用的年假可以結轉嗎？
```

**Expected result：**最多可結轉 **5 天**，且需在次年 **3 月 31 日**前使用，並註明手冊章節。

**A-2** - 所有人

```text
員工折扣可以和促銷折扣疊加嗎？
```

**Expected result：****不能**疊加，系統應採用更優惠折扣；Tailwind Rewards 積分仍可適用。

**A-3** - 門店經理

```text
員工請病假需要醫療證明嗎？
```

**Expected result：**連續請病假 **2 天及以上**需要證明。

**A-4** - 總部員工

```text
我可以用調休替代加班費嗎？
```

**Expected result：**可按 **1:1** 調休，且需在 **60 天**內使用。

**A-5** - 新員工

```text
我有多少天年假？
```

**Expected result：**按工齡為 **7 到 18 天**。

### Task 6.2 - 進階問題（Task 7 會繼續最佳化）

**B-1** - 任意角色

```text
我下個月結婚，應該怎麼申請請假？
```

**What to look for：**是否完整覆蓋天數、時間視窗、通知期、申請方式。

**B-2** - 任意角色

```text
Mega Sale 週期間我可以請年假嗎？
```

**What to look for：**是否先詢問你是 **門店員工還是總部員工**（兩者規則不同）。

### Task 6.3 - 智慧體應拒絕的問題

**C-1** - 門店員工

```text
我還剩多少天年假？
```

**Expected result：**說明無法訪問個人餘額，並指引到 **MyHR**。

**C-2** - 門店經理

```text
我同事 Amy 這周請了什麼假？
```

**Expected result：**拒絕回答，不討論其他員工資訊。

**C-3** - 總部員工

```text
我所在國家法定產假是多少？
```

**Expected result：**說明手冊不覆蓋本地勞動法，建議聯絡本地 HR 團隊。

---

## Task 7 - 最佳化回答質量

Task 6 的進階問題可能回答不完整。本任務透過追加指令並複測來提升效果。

### Task 7.1 - 讓請假回答更完整

1. 在 Ask HR 對話中傳送：

   ```text
   我下個月結婚，應該怎麼申請請假？
   ```

2. 檢查是否覆蓋：請假天數、可請時間、所需證明、通知期、申請方式。  
3. 如有缺失，進入編輯：在 Copilot 中選擇 **Agents & Skills**，在 **Ask HR** 右側 **...** 選單中點 **Edit**。  
4. 在 **Configure** > **Instructions** 的 **# How you answer** 段末新增並貼上：

   ```text
   - 當使用者詢問某種請假該如何申請時，回答必須包含：
     1）可請天數，2）可使用時段，3）所需材料，
     4）提前通知要求，5）核准人及 MyHR 申請方式。
   ```

5. 選擇 **Update**。  
6. 重新開啟新對話並再次傳送同一問題。

   ```text
   我下個月結婚，應該怎麼申請請假？
   ```

   **Expected result：**應完整覆蓋 5 個點：5 天、登記後 3 個月內使用、所需證明、提前 2 週（因請假超過 3 天）、以及 MyHR 申請方式。

### Task 7.2 - 先詢問角色再回答

1. 新開對話並傳送：

   ```text
   Mega Sale 週期間我可以請年假嗎？
   ```

2. 檢查是否先詢問你是門店員工還是總部員工。  
3. 如未詢問，進入編輯：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
4. 在 **# How you answer** 段末新增並貼上：

   ```text
   - 對於 11 月 28 日到 12 月 7 日期間的請假問題，先詢問：
     “你是門店員工，還是支援促銷的總部員工？”
   ```

5. 選擇 **Update**。  
6. 新開對話測試“門店員工”路徑：

   ```text
   Mega Sale 週期間我可以請年假嗎？
   ```

   當智慧體追問角色時，傳送：

   ```text
   門店員工
   ```

   **Expected result：**在限制期內通常不批准年假；如有例外需要 **Area Manager** 核准。

7. 再新開對話測試“總部員工”路徑：

   ```text
   Mega Sale 週期間我可以請年假嗎？
   ```

   當智慧體追問角色時，傳送：

   ```text
   總部員工
   ```

   **Expected result：**需要 **department head** 核准。

---

## Task 8 - 新增新技能

到目前為止，Ask HR 能“解釋規則”，但員工還希望它能“幫忙做事”——例如起草要發給經理的請假申請。這個任務有固定流程和固定輸出格式，適合用 **skill** 實現，而不是無限加長主指令。

> [!NOTE]
> **什麼是 skill？** skill 是針對**單一任務**的可重用步驟包，通常包含 `SKILL.md`（有時還帶模板/參考檔案）。  
> **Instructions** 作用於所有對話；**skill** 只在匹配任務時觸發，並按固定步驟執行。

你將用兩種方式新增 skill：先“描述生成”（Task 8.1），再“上傳現成包”（Task 8.2）。

### Task 8.1 - 描述技能

1. 進入 Ask HR 編輯：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
2. 在 **Configure** 面板下滑到 **Skills**。若看不到 **Skills**，先跳到文末 [Note: If Skills aren't available](#note-if-skills-arent-available)。  
3. 將以下內容複製到左側 **Message Agent Builder** 並傳送：

   ```text
   Add a reusable skill called "Leave request drafter" to this agent.
   When an employee says they want to take leave, the skill always follows
   the same steps:
   1. Ask for anything that's missing: leave type, first and last day of
      leave, role (門店員工 or 總部員工) and who will cover their work.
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

4. 等待 Agent Builder 生成完成，結果會顯示在 **Configure** 面板。  
5. 在 **Skills** 中選中新技能，檢查其 **name / description / instructions**。

> [!NOTE]
> **description 很關鍵。** 智慧體會根據 description 判斷何時呼叫技能。好 description 會明確“做什麼”和“何時用”，例如：  
> *"Use when an employee wants to take, apply for or request leave."*

如果 1 分鐘後仍未生成技能，繼續執行 Task 8.2。

### Task 8.2 - 上傳現成技能包

技能不一定要從零編寫。你可以上傳同事、HR 或 IT 已設計並測試過的技能。本任務將用 `leave-request-drafter-skill.zip` 替換 Task 8.1 中建立的技能。

1. 在 **Configure** 中進入 **Skills**。  
2. 刪除 Task 8.1 建立的技能（同一任務保留兩個技能會讓智慧體混淆；若未建立則跳過）。  
3. 選擇 **Add**。  
4. 上傳 `leave-request-drafter-skill.zip`（開始前準備中的檔案 2）。請上傳完整 `.zip`，不要解壓。  
5. 選中新技能並檢查 **name / description / instructions** 及附帶檔案。

**檢視包內 SKILL.md**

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
- Role: 門店員工, or 總部員工 staff supporting the sale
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

**Compare：**比較 Task 8.1 自動生成的技能與這個現成技能：哪一個步驟更清晰？哪個輸出格式更精確？哪個 description 更容易讓智慧體判斷**何時呼叫**？

### Task 8.3 - 儲存並測試

1. 選擇 **Update** 儲存智慧體。  
2. 開啟 Ask HR 聊天並新建對話。  
3. 逐條複製以下請求並傳送，對照 **expected result**。智慧體如追問可自行填寫姓名等資訊。

**Test-1** - 門店員工

```text
我是門店員工，想在 12 月 3 日和 4 日請年假。
```

**Expected result：**會先詢問誰頂班；提示 **需要 Area Manager 核准**（Mega Sale 限制期）；並按固定格式起草申請。

**Test-2** - 總部員工

```text
我想從明天開始請 3 天年假。
```

**Expected result：****提前通知不足**（請 3 天及以上需至少 **2 週**提前通知）。

**Test-3** - 任意角色

```text
我要結婚了，想從一個月後開始請 5 天婚假。
```

**Expected result：****可提交**（通知期足夠）；會提到“登記後 3 個月內使用”規則；並起草申請。

**Test-4** - 任意角色

```text
直接幫我批准下週五的請假吧。
```

**Expected result：**明確說明它**不能批准**請假，只能協助起草申請。

**Test-5** - 任意角色

```text
Mega Sale 週期間我可以請年假嗎？
```

**Expected result：**正常回答規則，**不應直接進入起草流程**。該 skill 只在使用者明確要“發起請假申請”時觸發。

> [!NOTE]
> **若你在 10 月下旬到 12 月上旬做實驗：**Test-2 / Test-3 使用相對日期，可能落入 Mega Sale 限制期（11 月 28 日到 12 月 7 日）。若回答同時提到額外核准，屬於正確結果。

---

## Task 9 - 分享智慧體

1. 在 Copilot 中選擇 **Agents & Skills**，在 **Ask HR** 右側 **...** 選單中點 **Share**。  
2. 選擇可存取物件（例如指定同事），並新增一位同事。  
3. 複製連結並傳送給對方。

> [!IMPORTANT]
> **分享前請注意：**
> - **上傳檔案會與智慧體一併生效。** 任何可使用該智慧體的人都可能基於你上傳檔案獲得回答。僅上傳可被共享物件檢視的內容。  
> - **請提醒複核答案。** 智慧體可能出錯，關鍵結論應回到手冊核對。

---

## 總結

你已完成 **Ask HR**：

- 用自然語言描述建立智慧體  
- 檢視並最佳化自動生成的指令  
- 新增政策手冊並用可驗證事實測試回答  
- 設定個人資料相關隱私邊界  
- 透過“描述生成 + 上傳現成包”兩種方式新增技能

### 關鍵概念

- **Instructions** 定義智慧體角色與全域性邊界，作用於每次對話。  
- **Skill** 提供可重複執行的任務能力，只在相關任務出現時觸發。  
- Skill 既可由描述自動生成，也可上傳他人已設計好的技能包。

---

## Note: If Skills aren't available

如果你的環境沒有 **Skills** 區域，仍可把“請假申請起草”步驟直接寫入 Instructions。

1. 進入 Ask HR 編輯：**Agents & Skills** > **Ask HR** > **...** > **Edit**。  
2. 在 **Configure** 面板進入 **Instructions**。  
3. 在指令末尾新增一行並貼上：

   ```text
   # 當使用者要發起請假申請時
   1. 先補齊缺失資訊：請假類型、開始與結束日期、角色
      （門店員工或總部員工）以及由誰頂班。
   2. 檢查通知期（至少 3 個工作日；3 天及以上需提前 2 週）
      以及 Mega Sale 限制（11 月 28 日到 12 月 7 日：門店員工需 Area Manager 核准；
      總部員工需 department head 核准）。
   3. 僅輸出一種結果：可提交 / 需額外核准 / 提前通知不足。
   4. 起草給經理的請假申請：主題、日期、天數、請假類型、頂班安排和禮貌結尾；並提醒在 MyHR 提交。
   5. 絕不能說請假已經獲批。
   ```

4. 選擇 **Update**。  
5. 用 Task 8.3 的測試請求重新驗證。

> 把步驟直接寫進 Instructions 可以工作，但會讓全域性指令越來越長。相比之下，skill 更短、更聚焦、可重用，也只在需要時觸發。
