---
title: Tailwind Traders 電子製造業 Labs（繁體中文）
lang: zh-Hant
---

# Tailwind Traders 電子製造業 Labs（繁體中文）

[English](../index.md) \| **繁體中文** \| [简体中文](../zh-cn/index.md)

[← 返回 MS-4019 實作 Lab 首頁](../../zh-tw/index.md)

歡迎使用 **Tailwind Traders Electronics Manufacturing Labs**。這組 Lab 以虛構的全球電子製造／EMS-ODM 公司為背景，先使用 Microsoft 365 Copilot 的 5 個 M02 內建 Agent 分析供應商、研究量產整備、優化提示、壓力測試提案並改善溝通；接著使用 Agent Builder 建立可回答人資問題、分析產線數據並產出固定格式每日快報的智慧體。全程不需要撰寫程式。

## Lab 情境

Tailwind Traders 在桃園、新竹、高雄與檳城設有 4 座 Final Assembly and Test（FATP）工廠，並有一個總部與研發中心。每年 10 月 15–21 日是 **Peak Shipment Week**，10 月 12–14 日則為換線與備料期。

這個旺季期間，生產、供應鏈、品質工程、工業工程、人資與營運分析團隊會同時需要：

- 一致且可追溯的人資政策回答
- 正確判讀 2,800 筆日班／夜班量產資料
- 相同格式的每日產線快報
- 明確區分「分析一次」與「可重複使用的業務規則」

> [!IMPORTANT]
> Tailwind Traders 與所有工廠、人物、政策、產品、日期與數字皆為虛構，僅供訓練使用。

## Session 0 - Prebuilt Agents

| Agent | Electronics Manufacturing 情境 | Lab |
|---|---|---|
| Analyst | 分析 4 座 FATP 廠、10 家供應商的 360 筆 Q3 IQC 與 OTD 稽核 | [開啟](../session-0-analyst/zh-tw/index.md) |
| Researcher | 彙整 AI 伺服器／車用電子量產整備、供應商風險與公開趨勢 | [開啟](../session-0-researcher/zh-tw/index.md) |
| Prompt Coach | 將夜班交接與供應商議題改寫為可執行、可驗證的提示 | [開啟](../session-0-prompt-coach/zh-tw/index.md) |
| Idea Coach | 壓力測試 TW-C2／MY-P4 AOI 與快速換線試點 | [開啟](../session-0-idea-coach/zh-tw/index.md) |
| Writing Coach | 改寫 Tier-1 客戶排程通知與跨廠換線備忘錄 | [開啟](../session-0-writing-coach/zh-tw/index.md) |

## Session 1 - Agent Builder

### Ask HR

- [開啟 Lab](../session-1-ask-hr/zh-tw/index.md)
- 建立只依《員工請假與福利指南》回答的人資智慧體。
- 新增 Leave request drafter skill，預檢通知期、輪班與 Peak Shipment 請假限制。

### Factory Performance Analyst

- [開啟 Lab](../session-1-factory-performance-analyst/zh-tw/index.md)
- 分析包含 2,800 筆、50 個 SKU 的 7 日量產資料。
- 比較內建 Analyst、自訂 Agent，以及 Agent + 固定格式 Skill。

## 開始前準備

| 你需要 | Session 0 - Prebuilt Agents | Ask HR | Factory Performance Analyst |
|---|:---:|:---:|:---:|
| 可存取 Microsoft 365 Copilot Chat 的工作帳號 | ✅ | ✅ | ✅ |
| 對應的內建 Agent（Analyst／Researcher／Prompt Coach／Idea Coach／Writing Coach；依授權、推出進度與管理員設定） | ✅ | – | – |
| 可上傳或離線閱讀本 Lab 提供的虛構 Excel／PDF／Word 資料 | ✅ | – | – |
| 支援嵌入式 PDF／Excel 知識的 **Microsoft 365 Copilot 授權**或 **Copilot Studio 隨用隨付（Copilot Credits）** | – | ✅ | ✅ |
| 僅有免費 Copilot Chat、未啟用用量計費 | 僅限「不使用 Work 來源」的 Session 0 備援步驟 | ❌ | ❌ |
| Agent Builder 的 Agent／Skills 功能 | – | ✅ | ✅ |
| 內建 Analyst（需 Microsoft 365 Copilot 授權） | Analyst Lab | – | Round 1 |
| Code Interpreter／資料分析能力 | 視 Agent 提供方式而定 | – | ✅ |
| 本 Lab 提供的檔案或 Skill ZIP | ✅ | ✅ | ✅ |
