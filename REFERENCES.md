# MS-4019 Custom Hands-On Lab 參考來源與內容出處

本檔是 repo 層級的來源紀錄，說明 Retail 與 Electronics Manufacturing Custom Hands-On Labs 在設計課程流程、操作步驟、產品說明與訓練素材時所參考的資訊。此檔刻意放在 `docs/` 之外，且不由 `README.md` 或 Lab Hub 連結。

## 1. 官方課程與 Lab 框架

以下來源用於確認 MS-4019 的課程範圍、四個模組、Lab 主題，以及官方執行入口：

- [MS-4019 課程（English）](https://learn.microsoft.com/en-us/training/courses/ms-4019)
- [MS-4019 課程（简体中文）](https://learn.microsoft.com/zh-cn/training/courses/ms-4019)
- [MS-4019 課程（繁體中文）](https://learn.microsoft.com/zh-tw/training/courses/ms-4019)
- [Microsoft Learning MS-4019 Lab Exercises Page](https://microsoftlearning.github.io/MS-4019-Transform-your-everyday-business-processes-with-agents/)
- [Microsoft Learning MS-4019 Lab Repository](https://github.com/MicrosoftLearning/MS-4019-Transform-your-everyday-business-processes-with-agents)
- [Module 1: Get started with agents](https://learn.microsoft.com/en-us/training/modules/get-started-no-code-copilot-agents-sharepoint/)
- [Module 2: Explore prebuilt Microsoft 365 Copilot agents](https://learn.microsoft.com/en-us/training/modules/explore-prebuilt-microsoft-365-copilot-agents/)
- [Module 3: Build and manage an agent](https://learn.microsoft.com/en-us/training/modules/build-manage-no-code-copilot-agent-sharepoint/)
- [Module 4: Share and use agents](https://learn.microsoft.com/en-us/training/modules/use-no-code-agents-sharepoint/)
- [MS-4019 官方影片系列](https://aka.ms/MS-4019onYouTube)

這些項目的 repo 證據集中在 `README.md:20-44` 與 `README.md:99-145`。

## 2. Microsoft 產品與操作依據

Custom Labs 的產品名稱、元件、權限、授權提醒與操作流程，主要以 Microsoft 官方文件為準。

### Microsoft 365 Copilot 與資料邊界

- [What is Microsoft 365 Copilot?](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview)
- [Overview of Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/copilot/overview)
- [How Microsoft 365 Copilot works](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-architecture)
- [Data, privacy, and security for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-privacy)
- [Agents for Microsoft 365 Copilot overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview)
- [Copilot Control System overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-control-system/overview)
- [Microsoft 365 Copilot Chat minimum requirements](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-chat-requirements)

### Session 0：Prebuilt Agents 與 Coach 模板

- [Agents built by Microsoft](https://support.microsoft.com/en-us/Microsoft-365-Copilot/agents-built-by-microsoft)
- [Get started with Analyst](https://support.microsoft.com/en-us/Microsoft-365-Copilot/get-started-with-analyst-in-microsoft-365-copilot)
- [Get started with Researcher](https://support.microsoft.com/en-us/Microsoft-365-Copilot/get-started-with-researcher-in-microsoft-365-copilot)
- [What is Researcher Agent?](https://learn.microsoft.com/en-us/microsoft-365/copilot/researcher-agent)
- [Create a Prompt Coach agent from a template](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-template-prompt-coach)
- [Create an Idea Coach agent from a template](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-template-idea-coach)
- [Create a Writing Coach agent from a template](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-template-writing-coach)

### Session 1–2：Agent Builder、Copilot Studio 與 SharePoint

- [Agent Builder in Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder)
- [Build agents with Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents)
- [Create an agent in SharePoint](https://support.microsoft.com/en-us/SharePoint/copilot-in-sharepoint/create-an-agent-in-sharepoint)
- [Manage agents in SharePoint](https://support.microsoft.com/en-us/SharePoint/copilot-in-sharepoint/manage-agents-in-sharepoint)
- [Share and manage agents built with Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-share-manage-agents)
- [Share an agent from SharePoint in Teams](https://support.microsoft.com/en-us/SharePoint/copilot-in-sharepoint/share-an-agent-from-sharepoint-in-teams)
- [Interact with agents in SharePoint](https://support.microsoft.com/en-us/SharePoint/copilot-in-sharepoint/interact-with-agents-in-sharepoint)

Lab 內的 Copilot Studio 執行入口是 [https://copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)。Retail Session 1–2 的流程、提示詞與驗收步驟來自下方列出的授權上游來源；Session 0 與 Electronics Manufacturing 的延伸內容則為本 repo 另外建立。

### 授權與計費

- [Microsoft 365 Copilot Pay-As-You-Go](https://learn.microsoft.com/en-us/microsoft-365/copilot/pay-as-you-go/overview)
- [Copilot Credits usage-based billing](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-overview-copilot-credits)
- [Choose which Copilot is right for your organization](https://learn.microsoft.com/en-us/microsoft-365/copilot/which-copilot-for-your-organization)

以上產品連結以 `README.md:56-145` 為 repo 內集中索引。

## 3. Repo 內的既有課程與示範參考

下列既有檔案可作為備課、示範及操作流程查閱來源；這不代表 Custom Lab 逐字複製其內容：

- `README.md`：官方課程、文件、影片與權威產品連結的集中索引。
- `docs/teaching-guide.md`：原創講師備課整理，用於模組時間、教學重點、Lab 前置檢查與示範建議。
- `DEMO/20260515-Cathy/`：歷史交付的財富管理、法遵、風險、數位轉型、ESG 與 Agent Builder 示範素材。
- `DEMO/20250909-MOMO/`：歷史交付的 Momoshop 示範與學員 Lab 指南。
- `DEMO/Prompt Guides/`：repo 保留的 Agent Prompt Guide 與示範檔案。
- [kristenchan/Agent-Retail](https://github.com/kristenchan/Agent-Retail) 的 pinned commit [`8ff3780634b7e776f39360eb6f8904806a47b842`](https://github.com/kristenchan/Agent-Retail/commit/8ff3780634b7e776f39360eb6f8904806a47b842)：Retail Session 1–2 的授權上游來源。導入時保留原始 Session 1–2 二進位 Lab 資產，僅正規化 Markdown 內部連結。

`docs/teaching-guide.md:1-4` 明確說明講師指南是原創整理，並非官方教材，也不是逐字轉載官方講師手冊、講者備忘或測驗解答。`docs/teaching-guide.md:184-211` 同時將 `DEMO/` 標示為歷史交付範例，而非官方教材。

Retail Session 1–2 的來源與授權紀錄可由 `git show 4cb663b^:docs/retail/index.md` 查證；該版本同時標示 Session 0 是本 repo 另外建立的原創延伸。

官方 BYOS 課程的 Analyst Lab 使用 Project Nexus 範例，而本 repo 的 Custom Session 0 Lab 另以 Tailwind Traders Retail／Electronics Manufacturing 原創資料提供可重現的共同輸入；兩者目的相近，但不視為同一套 Lab 檔案。此界線記載於 `docs/teaching-guide.md:84-108`。

## 4. Custom Lab 的原創、匯入與虛構內容

Retail 與 Electronics Manufacturing Labs 的公司、人物、規則、政策、流程、日期、數字與產業情境皆是訓練用虛構內容，但來源範圍不同：

- 使用虛構公司 **Tailwind Traders**。
- Retail **Session 1–2** 內容與二進位附件來自已授權的 `kristenchan/Agent-Retail` pinned upstream；後續可有 Markdown 連結、語系導覽與 Lab Hub 整合調整。
- Retail **Session 0**、Electronics Manufacturing track 與其新增素材由本 repo 原創建立。
- Retail track 使用健康與美容零售、Mega Sale Week、門市、會員與客服情境。
- Electronics Manufacturing track 使用 FATP 廠、供應商品質、換線、Peak Shipment Week 與產線績效情境。
- 未使用真實客戶、真實員工、真實供應商、真實財務或真實營運資料。
- 文件內的「外部基準」案例若寫入訓練 PDF，仍是虛構資料，不是可引用的真實研究。

來源依據包括：

- `docs/index.md:10-17`
- `docs/retail/zh-tw/index.md:12-14,55-68`
- `docs/electronics-manufacturing/zh-tw/index.md:12-26`
- `scripts/generate_prebuilt_agent_assets.py:761-822,868-928,1252`
- `scripts/generate_electronics_mfg_assets.py:353-360,459-466`

## 5. 訓練附件的產出方式

Lab 附件分為「repo 產生器可重現」與「保留自授權上游」兩類，不宣稱所有附件都能由本 repo 的腳本重新產生：

- `scripts/generate_prebuilt_agent_assets.py`
  - 只產出 Retail 與 Electronics Manufacturing 的 18 個 Session 0 虛構 XLSX、PDF、DOCX。
  - 固定隨機 seed、時間與 Python／套件版本，供重現與完整性驗證。
- `scripts/generate_electronics_mfg_assets.py`
  - 只產出 Electronics Manufacturing Session 1 的 HR PDF、2,800 筆生產資料與 Skill ZIP。
- Retail Session 1–2 的 PDF、XLSX、DOCX 與 ZIP 是保留自授權 upstream 的二進位資產，不由上述兩支腳本重新產生。

產生器入口與版本鎖定依據可見於：

- `scripts/generate_prebuilt_agent_assets.py:50-68`
- `scripts/generate_electronics_mfg_assets.py:54-71`

## 6. Researcher Lab 的公開來源規則

Researcher Lab 允許學員在課堂規則與租戶政策允許時，額外搜尋與特定產業背景相關的公開資訊，但這些公開資料是**執行 Lab 時由使用者查詢的來源**，不是預先寫入本 repo 的真實研究結論。

Lab 規定：

- 公開資料只能作產業背景，不能用來證明虛構公司 Tailwind Traders 的主張。
- 必須記錄來源標題、URL 與可查得的發布日期。
- 必須區分虛構 PDF 內容、PDF 中的虛構外部基準，以及真實公開網頁。
- 禁止把 PDF 的虛構 benchmark 當成真實研究或捏造網路引文。

證據可見於：

- `docs/retail/session-0-researcher/zh-tw/index.md:25-39,68-75`
- `scripts/generate_prebuilt_agent_assets.py:785-787,820-822`

## 7. GitHub Pages 與 Jekyll 發佈來源

網站發佈屬技術實作，不是 Lab 教學內容的來源。此 repo 使用：

- [GitHub Pages Jekyll documentation](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll)
- [actions/jekyll-build-pages](https://github.com/actions/jekyll-build-pages)
- [actions/configure-pages](https://github.com/actions/configure-pages)
- [actions/upload-pages-artifact](https://github.com/actions/upload-pages-artifact)
- [actions/deploy-pages](https://github.com/actions/deploy-pages)
- [jekyll-relative-links](https://github.com/benbalter/jekyll-relative-links)

實際 wiring 可見於 `.github/workflows/pages.yml:54-97`；內容完整性、base URL、asset、URL 與 fragment 驗證由 `scripts/verify_pages_site.py` 執行。

## 8. 明確排除的來源與宣告

本 Lab 並未聲稱使用以下內容作為公開教材來源：

- 非公開的 Microsoft 講師手冊、講者備忘或測驗解答。
- 真實 Microsoft 365 租戶中的 Outlook、Teams、OneDrive、SharePoint 或個人工作資料。
- 真實客戶、員工、供應商、銷售、薪資、庫存或財務資料。
- 未經驗證的第三方研究、新聞或產業數字。
- 將虛構 benchmark 當作真實研究引文。

Microsoft 產品與授權功能更新頻繁；遇到 UI、授權或功能落差，應優先重新查驗 `README.md` 的官方連結，並在實際租戶中操作確認。
