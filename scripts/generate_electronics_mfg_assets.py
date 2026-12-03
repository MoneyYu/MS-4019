#!/usr/bin/env python3
# /// script
# requires-python = "==3.12.13"
# dependencies = [
#   "openpyxl==3.1.5",
#   "pypdf==7.1.1",
#   "pypdfium2==5.15.2",
#   "reportlab==5.1.2",
# ]
# ///

# The publishing interpreter is pinned because Python/zlib versions can emit different
# but semantically identical compressed ZIP and XLSX containers.

from __future__ import annotations

import json
import random
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime
from importlib import metadata
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

import openpyxl
import pypdf
import pypdfium2
import reportlab
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_ROOT = ROOT / "docs" / "electronics-manufacturing"
LANGUAGES = ("en", "zh-tw", "zh-cn")
SEED = 4019
NAVY = "1F4E79"
STEEL_BLUE = "2B6CB0"
PALE_BLUE = "EAF2F8"
MAX_DOWNTIME_MINUTES = 360
LATEST_DAY_INDEX = 6
EXPECTED_ROWS = 2_800

EXPECTED_VERSIONS = {
    "openpyxl": "3.1.5",
    "pypdf": "7.1.1",
    "pypdfium2": "5.15.2",
    "reportlab": "5.1.2",
}
EXPECTED_PYTHON = (3, 12, 13)

FONT_PATHS = {
    "zh-tw": Path(r"C:\Windows\Fonts\msjh.ttc"),
    "zh-cn": Path(r"C:\Windows\Fonts\msyh.ttc"),
}

PLANTS = ("TW-N1", "TW-C2", "TW-S3", "MY-P4")
DAY_LABELS = ("15 Oct", "16 Oct", "17 Oct", "18 Oct", "19 Oct", "20 Oct", "21 Oct")
SHIFTS = ("Day", "Night")

PRODUCTS = {
    "AI Server Boards": (
        "TT-SRV-H200 Mainboard",
        "TT-SRV-B100 GPU Carrier",
        "TT-SRV-DP800 Backplane",
        "TT-SRV-BMC04 Management Module",
        "TT-SRV-CXL160 Memory Expansion Board",
        "TT-SRV-NIC400D Network Daughterboard",
        "TT-SRV-CPU12 Processor Interposer",
        "TT-SRV-PSB02 Power Shelf Board",
        "TT-SRV-SAS24 Storage Controller",
        "TT-SRV-ACC09 Accelerator Baseboard",
    ),
    "5G & Networking": (
        "TT-NET-800G Optical Transceiver",
        "TT-NET-5G-RU Radio Board",
        "TT-NET-SW48 Switch Mainboard",
        "TT-NET-WF7 Enterprise AP Board",
        "TT-NET-RAN16 DU Accelerator",
        "TT-NET-400G Line Card",
        "TT-NET-CORE2 Router Control Board",
        "TT-NET-PTP10 Timing Board",
        "TT-NET-FH80 Fronthaul Module",
        "TT-NET-CPE06 5G CPE Controller",
    ),
    "Industrial Power": (
        "TT-PWR-3200W Titanium PSU",
        "TT-PWR-48V DC Busbar",
        "TT-PWR-UPS10K Control PCB",
        "TT-PWR-GAN240 Adapter Module",
        "TT-PWR-20KW Rectifier Control",
        "TT-PWR-BMS48 Battery Interface",
        "TT-PWR-PDU32 Metering Board",
        "TT-PWR-SSR750 Solid-State Relay",
        "TT-PWR-EV22 Charger Controller",
        "TT-PWR-HVDC12 Isolation Monitor",
    ),
    "Automotive Electronics": (
        "TT-AUT-ADAS-V3 Domain Controller",
        "TT-AUT-BMS800 Battery Management",
        "TT-AUT-OBC11K Inverter PCB",
        "TT-AUT-LIDAR-TX Driver Board",
        "TT-AUT-IVI9 Cockpit Controller",
        "TT-AUT-RADAR4D Signal Processor",
        "TT-AUT-V2X50 Connectivity Board",
        "TT-AUT-CAM8 Vision SoC Carrier",
        "TT-AUT-EPB12 Brake Control Module",
        "TT-AUT-TBOX16 Telematics Gateway",
    ),
    "Edge & IoT Devices": (
        "TT-EDG-NPU16 AI Box PCB",
        "TT-EDG-IPC500 Rugged Board",
        "TT-EDG-HMI12 Display Controller",
        "TT-EDG-GW200 Industrial Gateway",
        "TT-EDG-POS08 Retail Terminal Board",
        "TT-EDG-M2M60 Cellular Router",
        "TT-EDG-SNS24 Sensor Hub",
        "TT-EDG-KIOSK15 Touch Controller",
        "TT-EDG-PLC20 Edge PLC Board",
        "TT-EDG-CAM360 Smart Camera Module",
    ),
}

CATEGORY_LINES = {
    "AI Server Boards": "L1-SRV",
    "5G & Networking": "L2-NET",
    "Industrial Power": "L3-PWR",
    "Automotive Electronics": "L4-AUT",
    "Edge & IoT Devices": "L5-EDG",
}

CATEGORY_VOLUME_BASE = {
    "AI Server Boards": 186,
    "5G & Networking": 164,
    "Industrial Power": 145,
    "Automotive Electronics": 156,
    "Edge & IoT Devices": 138,
}

CATEGORY_VALUE_BASE = {
    "AI Server Boards": 2_260,
    "5G & Networking": 1_360,
    "Industrial Power": 880,
    "Automotive Electronics": 760,
    "Edge & IoT Devices": 430,
}

PLANT_VOLUME = {
    "TW-N1": 1.06,
    "TW-C2": 1.02,
    "TW-S3": 0.97,
    "MY-P4": 0.93,
}

DAY_VOLUME = (1.42, 1.00, 0.94, 0.98, 0.91, 1.04, 0.96)
SHIFT_VOLUME = {"Day": 1.04, "Night": 0.92}

LOW_STOCK_FIXTURES = {
    (
        "TW-S3",
        "L1-SRV",
        "TT-SRV-CXL160 Memory Expansion Board",
    ): 432,
    (
        "MY-P4",
        "L2-NET",
        "TT-NET-5G-RU Radio Board",
    ): 378,
    (
        "TW-C2",
        "L4-AUT",
        "TT-AUT-OBC11K Inverter PCB",
    ): 414,
    (
        "TW-N1",
        "L5-EDG",
        "TT-EDG-GW200 Industrial Gateway",
    ): 286,
}

REPLENISHMENT_FIXTURE = (
    "MY-P4",
    "L3-PWR",
    "TT-PWR-UPS10K Control PCB",
)

LOW_YIELD_FIXTURES = {
    (
        "TW-C2",
        "L2-NET",
        "TT-NET-800G Optical Transceiver",
    ),
    (
        "TW-S3",
        "L4-AUT",
        "TT-AUT-ADAS-V3 Domain Controller",
    ),
}

LOCALE_DATA: dict[str, dict[str, Any]] = {
    "en": {
        "sheet": "Production",
        "headers": (
            "Date",
            "Plant",
            "Line Code",
            "Shift",
            "Category",
            "Product",
            "Planned Units",
            "Good Units",
            "Defect Units",
            "Output Value",
            "Downtime Mins",
            "Key Material Stock",
        ),
        "plants": {
            "TW-N1": "TW-N1 Taoyuan",
            "TW-C2": "TW-C2 Hsinchu",
            "TW-S3": "TW-S3 Kaohsiung",
            "MY-P4": "MY-P4 Penang",
        },
        "categories": {name: name for name in PRODUCTS},
        "shifts": {"Day": "Day", "Night": "Night"},
        "dates": {str(index): label for index, label in enumerate(DAY_LABELS)},
        "pdf_font": "Helvetica",
        "pdf_bold_font": "Helvetica-Bold",
        "pdf_title": "Employee Leave and Benefits Guide",
        "pdf_company_line": "Tailwind Traders | Electronics Manufacturing | Version 2.0",
        "pdf_footer": "Fictional training content. Do not use as employment policy.",
        "pdf_required_text": (
            "Peak Shipment Week",
            "12–21 October",
            "Night Shift",
            "Plant Manager",
        ),
    },
    "zh-tw": {
        "sheet": "生產資料",
        "headers": (
            "日期",
            "廠區",
            "產線代碼",
            "班別",
            "產品類別",
            "產品名稱",
            "計畫產量",
            "良品數",
            "不良品數",
            "產值金額",
            "停機分鐘",
            "關鍵料件庫存",
        ),
        "plants": {
            "TW-N1": "TW-N1 桃園一廠",
            "TW-C2": "TW-C2 新竹二廠",
            "TW-S3": "TW-S3 高雄三廠",
            "MY-P4": "MY-P4 檳城四廠",
        },
        "categories": {
            "AI Server Boards": "AI 伺服器主機板",
            "5G & Networking": "5G 與網通產品",
            "Industrial Power": "工業電源",
            "Automotive Electronics": "車用電子",
            "Edge & IoT Devices": "邊緣運算與 IoT 裝置",
        },
        "shifts": {"Day": "日班", "Night": "夜班"},
        "dates": {str(index): f"10月{index + 15}日" for index in range(7)},
        "pdf_font": "MSJH",
        "pdf_bold_font": "MSJH-Bold",
        "pdf_title": "員工請假與福利指南",
        "pdf_company_line": "Tailwind Traders｜電子製造業｜2.0 版",
        "pdf_footer": "本文件僅供訓練使用，不可作為正式人事政策。",
        "pdf_required_text": (
            "Peak Shipment Week",
            "10 月 12–21 日",
            "夜班",
            "廠長",
        ),
    },
    "zh-cn": {
        "sheet": "生产数据",
        "headers": (
            "日期",
            "厂区",
            "产线代码",
            "班别",
            "产品类别",
            "产品名称",
            "计划产量",
            "良品数",
            "不良品数",
            "产值金额",
            "停机分钟",
            "关键物料库存",
        ),
        "plants": {
            "TW-N1": "TW-N1 桃园一厂",
            "TW-C2": "TW-C2 新竹二厂",
            "TW-S3": "TW-S3 高雄三厂",
            "MY-P4": "MY-P4 槟城四厂",
        },
        "categories": {
            "AI Server Boards": "AI 服务器主板",
            "5G & Networking": "5G 与网络产品",
            "Industrial Power": "工业电源",
            "Automotive Electronics": "汽车电子",
            "Edge & IoT Devices": "边缘计算与 IoT 设备",
        },
        "shifts": {"Day": "日班", "Night": "夜班"},
        "dates": {str(index): f"10月{index + 15}日" for index in range(7)},
        "pdf_font": "MSYH",
        "pdf_bold_font": "MSYH-Bold",
        "pdf_title": "员工请假与福利指南",
        "pdf_company_line": "Tailwind Traders｜电子制造业｜2.0 版",
        "pdf_footer": "本文件仅供培训使用，不可作为正式人事政策。",
        "pdf_required_text": (
            "Peak Shipment Week",
            "10 月 12–21 日",
            "夜班",
            "厂长",
        ),
    },
}


HR_PAGES: dict[str, list[dict[str, Any]]] = {
    "en": [
        {
            "title": "1. About this guide and employee categories",
            "blocks": (
                ("p", "Tailwind Traders is a fictional global electronics manufacturing and EMS-ODM company operating four Final Assembly and Test plants and an R&D headquarters. This guide applies to permanent employees in the plants and at HQ/R&D."),
                ("p", "Leave balances, requests and approvals are managed in MyHR. Statutory leave, including maternity, paternity, military and civic obligations, follows local labor law and is outside this guide. Contact the local HR team for those entitlements."),
                ("table", ("Employee group", "Typical schedule", "Scope"), (
                    ("Factory floor / production staff", "Day Shift 08:00–17:00 or Night Shift 20:00–05:00", "FATP, SMT, cleanroom, QA, test and line leadership"),
                    ("HQ / R&D staff", "09:00–18:00 with core hours 10:00–16:00", "Hardware, firmware, QE, IE, procurement, finance and administration"),
                ), (145, 155, 210)),
                ("p", "Night Shift dating rule: a Night Shift is dated by the day it starts, not the next calendar morning. A shift starting on 12 or 21 October is inside the 12–21 October restriction period; a shift starting on 11 or 22 October is outside it."),
                ("p", "Training note: all companies, rules, dates, allowances and names in this document are fictional and exist only for the MS-4019 labs."),
            ),
        },
        {
            "title": "2. Leave types",
            "blocks": (
                ("table", ("Leave type", "Entitlement and key evidence", "Approval / limit"), (
                    ("Annual leave", "Less than 1 year: 7 days pro-rated; 1–2: 10; 3–4: 14; 5–9: 16; 10–14: 20; 15+: 24", "Manager approval; Peak Shipment rules may add an approver"),
                    ("Personal leave", "Up to 10 days unpaid per year for personal matters", "Manager approval"),
                    ("Sick leave", "Notify the supervisor as early as possible; factory floor staff notify at least 2 hours before shift start", "Medical certificate for 2+ consecutive days; upload within 3 working days of returning to work"),
                    ("Marriage leave", "8 paid days, taken within 3 months of marriage registration", "Marriage certificate copy uploaded to MyHR"),
                    ("Bereavement leave", "5 paid days for immediate family; 3 for grandparents/siblings; 1 for other relatives", "No advance notice"),
                    ("Shift transition recovery", "At least 24 hours continuous rest when moving between Day and Night shifts", "Planned with the shift supervisor"),
                ), (90, 250, 170)),
                ("p", "Leave days are inclusive. The first and last dates both count. Employees must not assume a leave request is approved until MyHR shows Approved."),
            ),
        },
        {
            "title": "3. Apply for leave and calculate notice",
            "blocks": (
                ("bullets", (
                    "Agree the dates with the manager and arrange complete work handover.",
                    "Factory floor employees name a certified relief operator for the same station or equivalent qualified cover.",
                    "Submit the request in MyHR and wait for the Approved status. A manager discussion alone is not approval.",
                )),
                ("table", ("Length of leave", "Minimum advance notice", "Exception"), (
                    ("1 or 2 days", "At least 3 working days (Monday–Friday)", "Sick and bereavement leave need no advance notice"),
                    ("3 or more consecutive days", "At least 14 calendar days", "The same sick and bereavement exception applies"),
                ), (125, 190, 195)),
                ("p", "Working-day notice excludes Saturday and Sunday. Calendar-day notice counts every day. For a pre-check, the employee's submission date is required; if they say 'tomorrow' or 'in one month', use today's date as the submission date."),
                ("p", "A complete request states leave type, first and last day, role, coverage arrangement, and any extra approver required by the Peak Shipment restriction."),
            ),
        },
        {
            "title": "4. Peak Shipment Week restriction: 12–21 October",
            "blocks": (
                ("p", "Peak Shipment Week is 15–21 October. Line changeover and material staging run from 12–14 October. The combined leave restriction is therefore 12–21 October, inclusive, and applies to annual and personal leave only."),
                ("table", ("Employee / situation", "Restricted leave", "Required action"), (
                    ("Factory floor / production staff", "Annual or personal leave", "Normally not approved; an exception needs Plant Manager approval"),
                    ("HQ / R&D supporting the peak event", "Annual or personal leave", "Department Head approval"),
                    ("HQ / R&D not supporting the peak event", "Annual or personal leave", "Standard manager approval"),
                    ("Anyone", "Sick or bereavement leave", "Not restricted"),
                    ("Anyone", "Marriage leave", "Standard marriage-leave and notice rules; no peak-event escalation"),
                ), (170, 145, 195)),
                ("p", "Boundary examples: a Night Shift starting 21 October is restricted; one starting 22 October is outside the restriction. At the opening boundary, a shift starting 12 October is restricted; a shift starting 11 October is not."),
                ("p", "If a date is ambiguous because the request says only '22 October' for an overnight shift, ask for the shift start date before deciding. Never infer that a 21 October Night Shift is the same as a 22 October day."),
            ),
        },
        {
            "title": "5. Overtime, shift allowances and recovery time",
            "blocks": (
                ("table", ("Item", "Rule", "Example / limit"), (
                    ("Overtime", "Must be agreed with the manager before it is worked", "Employee may choose paid overtime or 1:1 time off in lieu"),
                    ("Time off in lieu", "1 overtime hour equals 1 hour of leave", "Use within 60 days or it is paid out"),
                    ("Night Shift differential", "USD 18 per Night Shift", "Applies to completed shifts"),
                    ("Cleanroom Class-1000 allowance", "USD 120 per month", "For eligible cleanroom assignments"),
                    ("Peak Shipment full-attendance bonus", "USD 150", "15–21 October; stacks with shift and cleanroom allowances"),
                    ("Carry-over", "Up to 5 unused annual-leave days", "Use by 31 March of the following year"),
                ), (125, 205, 180)),
                ("p", "Overtime choices and attendance bonuses are payroll items. Ask HR may explain the guide, but it cannot verify an employee's overtime hours, pay statement or personal balance."),
            ),
        },
        {
            "title": "6. Employee benefits, privacy and contacts",
            "blocks": (
                ("table", ("Benefit", "Entitlement", "Key condition"), (
                    ("Employee purchase discount", "15% off Tailwind Traders smart edge devices", "Maximum 5 units per year; the better discount applies when a quarterly promotion is running"),
                    ("Health checks", "Annual health check after 1 year of service", "Semi-annual occupational hearing and vision screening for SMT and cleanroom work"),
                    ("Plant amenities", "On-site clinic, plant shuttle and cafeteria subsidy", "Availability follows the local plant schedule"),
                    ("Birthday voucher", "USD 80 in the employee's birthday month", "Issued through MyHR benefits"),
                    ("Training", "IPC-A-610 and Lean Six Sigma courses", "Free through Tailwind Manufacturing Academy"),
                ), (130, 205, 175)),
                ("p", "Privacy: leave balance and history are personal. Employees check their own records in MyHR. HR and managers do not share one employee's leave information with another employee."),
                ("p", "Contacts: local HR team for policy and statutory leave; Plant HRBP for plant staffing; IT Service Desk for MyHR access; EHS Office for occupational-health or shift-safety questions."),
            ),
        },
        {
            "title": "Appendix A. Quick-reference matrix and test cases",
            "blocks": (
                ("table", ("Topic", "Notice", "Evidence / approver", "Boundary"), (
                    ("Annual or personal leave", "3 working days for 1–2 days; 14 calendar days for 3+", "Factory floor: Plant Manager if 12–21 Oct and restricted", "Night Shift dated by shift start"),
                    ("Sick leave", "None", "Certificate for 2+ consecutive days; manager informed", "Not restricted during Peak Shipment Week"),
                    ("Bereavement leave", "None", "No automatic peak-period escalation", "Not restricted"),
                    ("Marriage leave", "Standard notice for 8-day leave", "Marriage certificate in MyHR", "No peak-period escalation"),
                ), (115, 120, 175, 100)),
                ("bullets", (
                    "Factory floor, 2 days annual leave, 18–19 October: needs Plant Manager approval; notice must be met.",
                    "HQ/R&D supporting the peak, 16–18 October: needs Department Head approval.",
                    "HQ/R&D not supporting the peak, 16–18 October: standard manager approval, still check the 14-day notice rule.",
                    "Factory floor Night Shift request dated 22 October: confirm whether the shift starts 21 or 22 October before applying the restriction.",
                )),
                ("p", "If the guide does not answer a question, say so and direct the employee to the local HR team. Never approve a leave request and never discuss another employee's records."),
            ),
        },
    ],
    "zh-tw": [
        {
            "title": "1. 指南適用範圍與員工類別",
            "blocks": (
                ("p", "Tailwind Traders 是虛構的全球電子製造與 EMS-ODM 公司，設有 4 座最終組裝與測試廠及總部研發中心。本指南適用於各廠區及總部／研發中心的正職員工。"),
                ("p", "請假餘額、申請與核准均由 MyHR 管理。產假、陪產假、兵役與公民義務等法定假別依各地勞動法辦理，不在本指南範圍內；請聯絡當地人資團隊。"),
                ("table", ("員工類別", "典型班別／時間", "適用工作"), (
                    ("產線／廠區人員", "日班 08:00–17:00；夜班 20:00–05:00", "FATP、SMT、無塵室、QA、測試及線長"),
                    ("總部／研發人員", "09:00–18:00；核心工作時間 10:00–16:00", "硬體、韌體、QE、IE、採購、財務及行政"),
                ), (145, 155, 210)),
                ("p", "夜班日期規則：夜班以「班別開始日」歸檔，不以隔日清晨日期判定。10 月 12 日或 10 月 21 日開始的夜班仍在 10 月 12–21 日限制期；10 月 11 日或 10 月 22 日開始則不在限制期內。"),
                ("p", "訓練聲明：本文件中的公司、規則、日期、津貼與姓名均為虛構，僅供 MS-4019 Lab 使用。"),
            ),
        },
        {
            "title": "2. 假別",
            "blocks": (
                ("table", ("假別", "權益與必要資料", "核准／限制"), (
                    ("特休", "未滿 1 年：7 天（按比例）；1–2 年：10 天；3–4 年：14 天；5–9 年：16 天；10–14 年：20 天；15 年以上：24 天", "主管核准；Peak Shipment 規則可能增加核准人"),
                    ("事假", "每年最多 10 天無薪事假", "主管核准"),
                    ("病假", "生病當日儘早通知主管；產線人員至少於班別開始前 2 小時通知", "連續 2 天以上需醫師證明；返班後 3 個工作日內上傳"),
                    ("婚假", "8 天有薪，須於結婚登記日起 3 個月內使用", "將結婚證書影本上傳 MyHR"),
                    ("喪假", "直系親屬 5 天有薪；祖父母／兄弟姊妹 3 天；其他親屬 1 天", "無需事先申請"),
                    ("換班休復", "由日班改夜班或由夜班改日班前，至少連續休息 24 小時", "與班別主管共同排班"),
                ), (85, 255, 170)),
                ("p", "請假天數採首尾日皆計算。只有 MyHR 顯示「已核准」時才算核准，口頭討論不等於核准。"),
            ),
        },
        {
            "title": "3. 請假申請與提前通知",
            "blocks": (
                ("bullets", (
                    "先與主管確認日期並完成工作交接。",
                    "產線人員須填寫同一工作站的合格代理人，或同等資格人員的代理安排。",
                    "於 MyHR 送出申請並等待「已核准」狀態；只有與主管討論不代表核准。",
                )),
                ("table", ("請假天數", "最少提前通知", "例外"), (
                    ("1 或 2 天", "至少 3 個工作日（週一至週五）", "病假與喪假免事前通知"),
                    ("連續 3 天以上", "至少 14 個日曆日", "病假與喪假同樣免事前通知"),
                ), (125, 190, 195)),
                ("p", "工作日通知不含週六、週日；日曆日通知則包含每天。進行預檢時必須知道申請送出日；若員工說「明天」或「一個月後」，以今天作為送出日。"),
                ("p", "完整申請必須包含假別、首末日、員工角色、代理安排，以及 Peak Shipment 限制期要求的額外核准人。"),
            ),
        },
        {
            "title": "4. Peak Shipment Week 請假限制：10 月 12–21 日",
            "blocks": (
                ("p", "Peak Shipment Week 為 10 月 15–21 日，產線換線與備料為 10 月 12–14 日；因此完整限制期為 10 月 12–21 日（含首尾日），僅適用於特休與事假。"),
                ("table", ("員工／情況", "限制假別", "必要處置"), (
                    ("產線／廠區人員", "特休或事假", "原則上不核准；例外需廠長核准"),
                    ("支援旺季出貨的總部／研發人員", "特休或事假", "需部門主管核准"),
                    ("未支援旺季出貨的總部／研發人員", "特休或事假", "依一般主管核准"),
                    ("任何員工", "病假或喪假", "不受限制"),
                    ("任何員工", "婚假", "依婚假與一般通知規則；不需旺季額外核准"),
                ), (180, 135, 195)),
                ("p", "邊界範例：10 月 21 日開始的夜班受限制；10 月 22 日開始的夜班不受限制。限制期起點同理：10 月 12 日開始受限制，10 月 11 日開始不受限制。"),
                ("p", "若申請只寫「10 月 22 日」的跨夜班別，先確認班別開始日，再判定是否進入限制期；不可把 10 月 21 日夜班直接視為 10 月 22 日的日班。"),
            ),
        },
        {
            "title": "5. 加班、輪班津貼與補休",
            "blocks": (
                ("table", ("項目", "規則", "範例／上限"), (
                    ("加班", "加班前必須經主管同意", "可選加班費或 1:1 補休"),
                    ("補休", "加班 1 小時＝補休 1 小時", "需於 60 天內使用，否則改發加班費"),
                    ("夜班津貼", "每次夜班 USD 18", "適用完成的班次"),
                    ("Class-1000 無塵室津貼", "每月 USD 120", "適用合資格無塵室工作"),
                    ("Peak Shipment 全勤獎金", "USD 150", "10 月 15–21 日，可與夜班／無塵室津貼併計"),
                    ("特休遞延", "最多遞延 5 天未休特休", "須於次年 3 月 31 日前使用"),
                ), (135, 200, 175)),
                ("p", "加班選擇與出勤獎金屬薪資項目。Ask HR 可以解釋本指南，但不能查詢員工工時、薪資單或個人假別餘額。"),
            ),
        },
        {
            "title": "6. 員工福利、隱私與聯絡窗口",
            "blocks": (
                ("table", ("福利", "內容", "重要條件"), (
                    ("員工購機折扣", "Tailwind Traders 智慧邊緣裝置享 15% 折扣", "每年最多 5 台；季度促銷期間採較優惠折扣，不能疊加"),
                    ("健康檢查", "年資滿 1 年享年度健康檢查", "SMT 與無塵室人員每半年做職業聽力／視力篩檢"),
                    ("廠區設施", "廠內診所、交通車與餐費補助", "依各廠區時程"),
                    ("生日禮券", "生日月份 USD 80", "由 MyHR 福利功能發放"),
                    ("訓練", "IPC-A-610 與 Lean Six Sigma 課程", "由 Tailwind Manufacturing Academy 免費提供"),
                ), (130, 205, 175)),
                ("p", "隱私：假別餘額與紀錄屬個人資料。員工應在 MyHR 查看自己的紀錄；人資與主管不得把一名員工的請假資訊告訴其他員工。"),
                ("p", "聯絡窗口：政策／法定假洽當地人資；廠區人力安排洽 Plant HRBP；MyHR 無法登入洽 IT Service Desk；職業健康或輪班安全洽 EHS Office。"),
            ),
        },
        {
            "title": "附錄 A：快速規則表與測試案例",
            "blocks": (
                ("table", ("主題", "提前通知", "證明／核准人", "邊界"), (
                    ("特休或事假", "1–2 天：3 個工作日；3 天以上：14 個日曆日", "10 月 12–21 日產線人員需廠長核准", "夜班以開始日計"),
                    ("病假", "免", "連續 2 天以上需醫師證明並通知主管", "Peak Shipment 期間不受限制"),
                    ("喪假", "免", "無旺季自動額外核准", "不受限制"),
                    ("婚假", "依 8 天請假的一般通知規則", "MyHR 結婚證書", "無旺季額外核准"),
                ), (100, 135, 175, 100)),
                ("bullets", (
                    "產線人員於 10 月 18–19 日請 2 天特休：需廠長核准，且仍要符合提前通知。",
                    "支援旺季出貨的總部／研發人員於 10 月 16–18 日請假：需部門主管核准。",
                    "未支援旺季出貨的總部／研發人員於 10 月 16–18 日請假：一般主管核准，但仍檢查 14 天通知。",
                    "10 月 22 日跨夜班申請：先確認班別開始於 21 日或 22 日，再套用限制。",
                )),
                ("p", "若指南沒有答案，直接說明並請員工聯絡當地人資。絕不可替員工核准，也不得討論其他員工的紀錄。"),
            ),
        },
    ],
    "zh-cn": [
        {
            "title": "1. 指南适用范围与员工类别",
            "blocks": (
                ("p", "Tailwind Traders 是虚构的全球电子制造与 EMS-ODM 公司，设有 4 座最终组装与测试厂和一个总部研发中心。本指南适用于各厂区和总部／研发中心的正式员工。"),
                ("p", "休假余额、申请与审批均由 MyHR 管理。产假、陪产假、兵役与公民义务等法定休假遵循当地劳动法，不在本指南范围内；请联系当地人力资源团队。"),
                ("table", ("员工类别", "典型班次／时间", "适用工作"), (
                    ("产线／厂区人员", "日班 08:00–17:00；夜班 20:00–05:00", "FATP、SMT、洁净室、QA、测试和线长"),
                    ("总部／研发人员", "09:00–18:00；核心工作时间 10:00–16:00", "硬件、固件、QE、IE、采购、财务及行政"),
                ), (145, 155, 210)),
                ("p", "夜班日期规则：夜班按“班次开始日”记录，而不是按次日清晨日期判断。10 月 12 日或 10 月 21 日开始的夜班仍在 10 月 12–21 日限制期；10 月 11 日或 10 月 22 日开始则不在限制期内。"),
                ("p", "培训声明：本文件中的公司、规则、日期、津贴与姓名均为虚构，仅供 MS-4019 Lab 使用。"),
            ),
        },
        {
            "title": "2. 假期类型",
            "blocks": (
                ("table", ("假期类型", "权益与所需材料", "审批／限制"), (
                    ("年假", "不足 1 年：7 天（按比例）；1–2 年：10 天；3–4 年：14 天；5–9 年：16 天；10–14 年：20 天；15 年以上：24 天", "主管审批；Peak Shipment 规则可能增加审批人"),
                    ("事假", "每年最多 10 天无薪事假", "主管审批"),
                    ("病假", "生病当天尽早通知主管；产线人员至少在班次开始前 2 小时通知", "连续 2 天以上需医疗证明；返岗后 3 个工作日内上传"),
                    ("婚假", "8 天带薪，需在结婚登记日起 3 个月内使用", "将结婚证明副本上传至 MyHR"),
                    ("丧假", "直系亲属 5 天带薪；祖父母／兄弟姐妹 3 天；其他亲属 1 天", "无需提前申请"),
                    ("换班恢复", "由日班转夜班或由夜班转日班前，至少连续休息 24 小时", "与班次主管共同排班"),
                ), (85, 255, 170)),
                ("p", "休假天数包含首日和末日。只有 MyHR 显示“已批准”时才表示批准，口头讨论不等于批准。"),
            ),
        },
        {
            "title": "3. 申请休假与提前通知",
            "blocks": (
                ("bullets", (
                    "先与主管确认日期并完成工作交接。",
                    "产线人员须填写同一岗位的合格代理人，或同等资格人员的替班安排。",
                    "在 MyHR 提交申请并等待“已批准”状态；只与主管讨论不代表批准。",
                )),
                ("table", ("休假天数", "最少提前通知", "例外"), (
                    ("1 或 2 天", "至少 3 个工作日（周一至周五）", "病假与丧假无需提前通知"),
                    ("连续 3 天以上", "至少 14 个日历日", "病假与丧假同样无需提前通知"),
                ), (125, 190, 195)),
                ("p", "工作日通知不包含周六、周日；日历日通知包含每天。预检时必须知道申请提交日；如果员工说“明天”或“一个月后”，以今天作为提交日。"),
                ("p", "完整申请必须包含假期类型、开始与结束日期、员工角色、替班安排，以及 Peak Shipment 限制期要求的额外审批人。"),
            ),
        },
        {
            "title": "4. Peak Shipment Week 休假限制：10 月 12–21 日",
            "blocks": (
                ("p", "Peak Shipment Week 为 10 月 15–21 日，产线换线与备料为 10 月 12–14 日；因此完整限制期为 10 月 12–21 日（含首尾日），仅适用于年假与事假。"),
                ("table", ("员工／情形", "限制假期", "必要处理"), (
                    ("产线／厂区人员", "年假或事假", "通常不批准；例外需厂长批准"),
                    ("支持旺季出货的总部／研发人员", "年假或事假", "需部门主管批准"),
                    ("不支持旺季出货的总部／研发人员", "年假或事假", "按正常主管审批"),
                    ("任何员工", "病假或丧假", "不受限制"),
                    ("任何员工", "婚假", "按婚假与常规通知规则；无需旺季额外审批"),
                ), (180, 135, 195)),
                ("p", "边界示例：10 月 21 日开始的夜班受限制；10 月 22 日开始的夜班不受限制。限制期起点同理：10 月 12 日开始受限制，10 月 11 日开始不受限制。"),
                ("p", "如果申请只写“10 月 22 日”的跨夜班次，先确认班次开始日，再判断是否进入限制期；不可把 10 月 21 日夜班直接视为 10 月 22 日日班。"),
            ),
        },
        {
            "title": "5. 加班、班次津贴与补休",
            "blocks": (
                ("table", ("项目", "规则", "示例／上限"), (
                    ("加班", "加班前必须经主管同意", "可选加班费或 1:1 补休"),
                    ("补休", "加班 1 小时＝补休 1 小时", "须在 60 天内使用，否则改发加班费"),
                    ("夜班津贴", "每个夜班 USD 18", "适用于完成的班次"),
                    ("Class-1000 洁净室津贴", "每月 USD 120", "适用于符合条件的洁净室岗位"),
                    ("Peak Shipment 全勤奖金", "USD 150", "10 月 15–21 日，可与夜班／洁净室津贴合并"),
                    ("年假结转", "最多结转 5 天未休年假", "须在次年 3 月 31 日前使用"),
                ), (135, 200, 175)),
                ("p", "加班选择与出勤奖金属于薪资项目。Ask HR 可以解释本指南，但不能查询员工工时、工资单或个人休假余额。"),
            ),
        },
        {
            "title": "6. 员工福利、隐私与联系窗口",
            "blocks": (
                ("table", ("福利", "内容", "重要条件"), (
                    ("员工购机折扣", "Tailwind Traders 智能边缘设备享 15% 折扣", "每年最多 5 台；季度促销期间采用更优惠折扣，不能叠加"),
                    ("健康检查", "工作满 1 年享年度健康检查", "SMT 与洁净室人员每半年进行职业听力／视力筛查"),
                    ("厂区设施", "厂内诊所、班车与餐费补贴", "依各厂区时间安排"),
                    ("生日礼券", "生日月份 USD 80", "通过 MyHR 福利功能发放"),
                    ("培训", "IPC-A-610 与 Lean Six Sigma 课程", "由 Tailwind Manufacturing Academy 免费提供"),
                ), (130, 205, 175)),
                ("p", "隐私：休假余额与记录属于个人数据。员工应在 MyHR 查看自己的记录；人力资源与主管不得将一名员工的休假信息告诉其他员工。"),
                ("p", "联系窗口：政策／法定休假联系当地人力资源；厂区人员安排联系 Plant HRBP；MyHR 无法登录联系 IT Service Desk；职业健康或班次安全联系 EHS Office。"),
            ),
        },
        {
            "title": "附录 A：快速规则表与测试案例",
            "blocks": (
                ("table", ("主题", "提前通知", "证明／审批人", "边界"), (
                    ("年假或事假", "1–2 天：3 个工作日；3 天以上：14 个日历日", "10 月 12–21 日产线人员需厂长批准", "夜班按开始日计算"),
                    ("病假", "免", "连续 2 天以上需医疗证明并通知主管", "Peak Shipment 期间不受限制"),
                    ("丧假", "免", "无旺季自动额外审批", "不受限制"),
                    ("婚假", "按 8 天假期的一般通知规则", "MyHR 结婚证明", "无旺季额外审批"),
                ), (100, 135, 175, 100)),
                ("bullets", (
                    "产线人员在 10 月 18–19 日请 2 天年假：需要厂长批准，并仍须满足提前通知。",
                    "支持旺季出货的总部／研发人员在 10 月 16–18 日休假：需要部门主管批准。",
                    "不支持旺季出货的总部／研发人员在 10 月 16–18 日休假：正常主管批准，但仍检查 14 天通知。",
                    "10 月 22 日跨夜班申请：先确认班次开始于 21 日或 22 日，再应用限制。",
                )),
                ("p", "若指南没有答案，应直接说明并请员工联系当地人力资源。绝不可替员工批准，也不得讨论其他员工的记录。"),
            ),
        },
    ],
}


LEAVE_SKILLS = {
    "en": """---
name: leave-request-drafter
description: Drafts a Tailwind Traders leave request and pre-checks notice, shift and Peak Shipment rules. Use when an employee wants to take, apply for or request leave, or asks for help writing a leave request.
---

# Leave request drafter

## Step 1 - Collect the missing details

Ask once for anything missing:
- Leave type
- First and last day of leave
- Submission date. Use today for relative phrases such as “tomorrow” or “in one month” if the employee has not provided another date.
- Role: factory floor / production, or HQ/R&D
- For HQ/R&D, ask whether the employee supports Peak Shipment Week when the dates overlap 12–21 October
- For factory floor overnight shifts, ask for the shift start date. Always confirm it when the request mentions 12 or 22 October.
- Who will cover the station or work

## Step 2 - Pre-check the rules

Use the Employee Leave and Benefits Guide:
1. Notice: 1–2 days needs at least 3 Monday–Friday working days; 3 or more consecutive days needs at least 14 calendar days. Sick and bereavement leave need no advance notice.
2. Peak Shipment restriction (12–21 October, inclusive):
   - Applies only to annual and personal leave.
   - Factory floor: Plant Manager approval.
   - HQ/R&D supporting the peak: Department Head approval.
   - HQ/R&D not supporting the peak or marriage leave: standard approval.
   - Sick and bereavement leave: not restricted.
   - A Night Shift is dated by its start date. A shift starting 21 October is restricted; a shift starting 22 October is outside.
3. Leave-specific rules, for example marriage leave is 8 days within 3 months of registration.

## Step 3 - Show one pre-check result

Show exactly one status and one sentence of explanation with the guide section:
- ✅ Looks OK to submit
- ⚠️ Needs extra approval
- ❌ Not enough notice

## Step 4 - Draft the manager message

Subject: Leave request – <leave type> – <first day> to <last day>

Hi <manager>,

I’d like to request <number> day(s) of <leave type> from <first day> to <last day>.
Cover: <name> will look after <work>.
<If extra approval is required, name the approver and the Peak Shipment rule.>

I’ll submit the request in MyHR once you are comfortable with it.

Thank you,
<employee name>

## Rules

- Never say the leave is approved.
- Never guess a personal leave balance; direct the employee to MyHR.
- Show how the number of days and notice period were counted.
- Keep the complete reply under 200 words.
""",
    "zh-tw": """---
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
""",
    "zh-cn": """---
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
""",
}


FLASH_SKILLS = {
    "en": """---
name: daily-production-flash-report
description: Creates the Peak Shipment daily production flash report in a fixed format. Use when the user explicitly requests a production flash report, daily factory summary, or daily report, regardless of how the date is phrased. Do not use for a normal stock, yield, or performance analysis question.
---

# Daily production flash report

## Steps

1. Confirm the report date. Default to 21 Oct only when no date is supplied or the user explicitly asks for the latest date. For an out-of-range date or any relative date such as “today” or “yesterday”, list 15–21 Oct and ask which date to use.
2. Use Python for every number. Do not estimate.
3. Rank days and categories by total Output Value.
4. Compare the report date with the previous day; skip the comparison for 15 Oct.
5. For material risk, use the Night shift end-of-day snapshot on that date and flag Key Material Stock below 500. Never sum stock across shifts or days.
6. For yield risk, first filter the workbook to the report date, then use weighted yield: sum(Good Units) / (sum(Good Units) + sum(Defect Units)). Flag results below 95.0% at Plant, Line Code and Product grain across both shifts on that date.
7. Fill flash-report-template.md without changing the headings or order.
8. Add one bar chart: Output Value by Category for the report date.

## Rules

- Show money and units as whole numbers.
- Keep body text, excluding tables and the chart, under 150 words.
- If manufacturing cost or gross margin is requested, write “Not in the data”.
""",
    "zh-tw": """---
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
""",
    "zh-cn": """---
name: daily-production-flash-report
description: 以固定格式生成 Peak Shipment 每日量产快报；只有用户明确要求生产快报、每日工厂摘要或日报时使用，不论日期如何表述。不要用于一般库存、良率或绩效分析问题。
---

# 每日量产快报

## 步骤

1. 确认报表日期。只有未提供日期，或用户明确要求“最新一天”时，才默认使用 10 月 21 日。若日期超出范围，或用户使用“今天／昨天”等相对日期，先列出 10 月 15–21 日并询问使用哪一天。
2. 所有数字都必须使用 Python 计算，不得估算。
3. 按总产值金额为日期与产品类别排序。
4. 与前一天比较；10 月 15 日跳过前日比较。
5. 物料风险使用当日夜班的日终快照，将关键物料库存低于 500 标记为警示；不可跨班次或跨日期累加库存。
6. 良率风险先将数据筛选到报表日期，再使用加权良率：总良品数 ÷（总良品数＋总不良品数）；在该日期跨两个班次、按厂区、产线代码与产品层级汇总，低于 95.0% 时警示。
7. 按 flash-report-template.md 填写，不可改变标题或顺序。
8. 添加一张“各产品类别产值金额”柱状图。

## 规则

- 金额与件数显示整数。
- 图表与表格之外正文少于 150 字。
- 若询问制造成本或毛利，回答“数据中没有”。
""",
}


FLASH_TEMPLATES = {
    "en": """# ⚡ Peak Shipment production flash report – <date> (Day <n> of 7)

## Headline
<one sentence: the most important production result of the day>

## Key numbers
| Output value | vs previous day | Good units | Weighted yield | Downtime mins |

## Top 5 products (by output value)
| # | Product | Output value | Good units |

## 🚨 Material and yield alerts
| Plant | Line | Product | Alert |

## Actions for today
<up to 3 actions, each with an owner team>
""",
    "zh-tw": """# ⚡ Peak Shipment 每日量產快報－<日期>（第 <n>／7 天）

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
""",
    "zh-cn": """# ⚡ Peak Shipment 每日量产快报－<日期>（第 <n>／7 天）

## 核心结论
<用一句话说明当日最重要的生产结果>

## 关键数字
| 产值金额 | 与前一日比较 | 良品数 | 加权良率 | 停机分钟 |

## 产值前 5 名产品
| # | 产品 | 产值金额 | 良品数 |

## 🚨 物料与良率警示
| 厂区 | 产线 | 产品 | 警示 |

## 今日行动
<最多 3 项，并指定负责团队>
""",
}


def _check_versions() -> None:
    actual_python = sys.version_info[:3]
    if actual_python != EXPECTED_PYTHON:
        expected = ".".join(map(str, EXPECTED_PYTHON))
        actual = ".".join(map(str, actual_python))
        raise RuntimeError(
            f"CPython {actual} is not supported for publishing; "
            f"use `uv run --python {expected}`"
        )
    for package, expected in EXPECTED_VERSIONS.items():
        actual = metadata.version(package)
        if actual != expected:
            raise RuntimeError(f"{package} {actual} does not match pinned {expected}")


def _preflight_fonts() -> None:
    required_fonts = [
        *FONT_PATHS.values(),
        FONT_PATHS["zh-tw"].with_name("msjhbd.ttc"),
        FONT_PATHS["zh-cn"].with_name("msyhbd.ttc"),
    ]
    missing = [str(path) for path in required_fonts if not path.is_file()]
    if missing:
        raise FileNotFoundError(
            "Required Windows CJK font files are missing: " + ", ".join(missing)
        )


def _register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("MSJH", str(FONT_PATHS["zh-tw"]), subfontIndex=0))
    pdfmetrics.registerFont(TTFont("MSJH-Bold", str(FONT_PATHS["zh-tw"].with_name("msjhbd.ttc")), subfontIndex=0))
    pdfmetrics.registerFont(TTFont("MSYH", str(FONT_PATHS["zh-cn"]), subfontIndex=0))
    pdfmetrics.registerFont(TTFont("MSYH-Bold", str(FONT_PATHS["zh-cn"].with_name("msyhbd.ttc")), subfontIndex=0))


def _fixture_key(plant: str, category: str, product: str) -> tuple[str, str, str]:
    return plant, CATEGORY_LINES[category], product


def _build_records() -> list[dict[str, Any]]:
    rng = random.Random(SEED)
    records: list[dict[str, Any]] = []

    for day_index, date_label in enumerate(DAY_LABELS):
        for plant in PLANTS:
            for category_index, (category, product_names) in enumerate(PRODUCTS.items()):
                line = CATEGORY_LINES[category]
                for product_index, product in enumerate(product_names):
                    key = (plant, line, product)
                    low_yield = key in LOW_YIELD_FIXTURES

                    for shift_index, shift in enumerate(SHIFTS):
                        product_factor = 0.86 + 0.035 * product_index
                        planned_units = round(
                            CATEGORY_VOLUME_BASE[category]
                            * product_factor
                            * PLANT_VOLUME[plant]
                            * DAY_VOLUME[day_index]
                            * SHIFT_VOLUME[shift]
                            * rng.uniform(0.96, 1.04)
                        )

                        if low_yield:
                            yield_rate = rng.uniform(0.918, 0.938)
                        else:
                            yield_rate = rng.uniform(0.972, 0.993)

                        good_units = max(1, round(planned_units * yield_rate))
                        defect_units = planned_units - good_units
                        unit_value = round(
                            CATEGORY_VALUE_BASE[category]
                            * (0.88 + 0.025 * product_index),
                            -1,
                        )
                        output_value = int(good_units * unit_value)

                        downtime = rng.randint(0, 9)
                        if rng.random() < 0.18:
                            downtime += rng.randint(8, 14)
                        if low_yield:
                            downtime += rng.randint(18, 26)

                        stock = int(
                            2_650
                            + product_index * 52
                            + PLANTS.index(plant) * 92
                            + category_index * 44
                            - day_index * 178
                            - shift_index * 46
                            - rng.randint(0, 36)
                        )

                        if day_index == LATEST_DAY_INDEX:
                            if key in LOW_STOCK_FIXTURES:
                                stock = (
                                    540 + product_index * 3 + PLANTS.index(plant) * 4
                                    if shift == "Day"
                                    else LOW_STOCK_FIXTURES[key]
                                )
                            elif key == REPLENISHMENT_FIXTURE:
                                stock = 460 if shift == "Day" else 1_250
                            else:
                                stock = max(stock, 660)

                        records.append(
                            {
                                "day_index": day_index,
                                "date": date_label,
                                "plant": plant,
                                "line": line,
                                "shift": shift,
                                "category": category,
                                "product": product,
                                "planned_units": planned_units,
                                "good_units": good_units,
                                "defect_units": defect_units,
                                "output_value": output_value,
                                "downtime_mins": downtime,
                                "key_material_stock": stock,
                            }
                        )

    return records


def _validate_records(records: list[dict[str, Any]]) -> dict[str, Any]:
    if len(records) != EXPECTED_ROWS:
        raise AssertionError(f"Expected {EXPECTED_ROWS} records, got {len(records)}")

    unique_products = {record["product"] for record in records}
    if len(unique_products) != 50:
        raise AssertionError(f"Expected 50 products, got {len(unique_products)}")

    for record in records:
        if CATEGORY_LINES[record["category"]] != record["line"]:
            raise AssertionError("Line/category mapping drift detected")

    output_by_day: dict[int, int] = defaultdict(int)
    units_by_day: dict[int, int] = defaultdict(int)
    output_by_category: dict[str, int] = defaultdict(int)
    units_by_category: dict[str, int] = defaultdict(int)
    downtime_by_shift: dict[tuple[int, str, str, str], int] = defaultdict(int)

    for record in records:
        output_by_day[record["day_index"]] += record["output_value"]
        units_by_day[record["day_index"]] += record["good_units"]
        output_by_category[record["category"]] += record["output_value"]
        units_by_category[record["category"]] += record["good_units"]
        downtime_by_shift[
            (
                record["day_index"],
                record["plant"],
                record["line"],
                record["shift"],
            )
        ] += record["downtime_mins"]

    if max(output_by_day, key=output_by_day.get) != 0:
        raise AssertionError("15 Oct must be the best day by Output Value")
    if max(units_by_day, key=units_by_day.get) != 0:
        raise AssertionError("15 Oct must be the best day by Good Units")
    if max(output_by_category, key=output_by_category.get) != "AI Server Boards":
        raise AssertionError("AI Server Boards must lead Output Value")
    if max(units_by_category, key=units_by_category.get) != "AI Server Boards":
        raise AssertionError("AI Server Boards must lead Good Units")

    sorted_day_output = sorted(output_by_day.values(), reverse=True)
    day_margin = sorted_day_output[0] / sorted_day_output[1]
    if day_margin < 1.12:
        raise AssertionError("Best day must lead second place by at least 12%")

    max_downtime = max(downtime_by_shift.values())
    if max_downtime > MAX_DOWNTIME_MINUTES:
        raise AssertionError(
            f"Downtime budget exceeded: {max_downtime} > {MAX_DOWNTIME_MINUTES}"
        )

    latest_night_low = [
        record
        for record in records
        if record["day_index"] == LATEST_DAY_INDEX
        and record["shift"] == "Night"
        and record["key_material_stock"] < 500
    ]
    latest_any_low = [
        record
        for record in records
        if record["day_index"] == LATEST_DAY_INDEX
        and record["key_material_stock"] < 500
    ]
    if len(latest_night_low) != 4:
        raise AssertionError(
            f"Expected 4 Night closing low-stock rows, got {len(latest_night_low)}"
        )
    if len(latest_any_low) != 5:
        raise AssertionError(
            f"Expected naive date-only filter to return 5 rows, got {len(latest_any_low)}"
        )
    replenishment = [
        record
        for record in records
        if record["day_index"] == LATEST_DAY_INDEX
        and _fixture_key(record["plant"], record["category"], record["product"])
        == REPLENISHMENT_FIXTURE
    ]
    replenishment_by_shift = {
        record["shift"]: record["key_material_stock"] for record in replenishment
    }
    if replenishment_by_shift != {"Day": 460, "Night": 1_250}:
        raise AssertionError("Replenishment distinguishing fixture drifted")

    latest_yield_groups: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        if record["day_index"] == LATEST_DAY_INDEX:
            latest_yield_groups[(record["plant"], record["line"], record["product"])].append(record)

    low_yield = []
    for key, group in latest_yield_groups.items():
        good = sum(item["good_units"] for item in group)
        defect = sum(item["defect_units"] for item in group)
        if good + defect:
            yield_rate = good / (good + defect)
            if yield_rate < 0.95:
                low_yield.append((key, yield_rate))

    if {key for key, _ in low_yield} != LOW_YIELD_FIXTURES:
        raise AssertionError("Latest-date low-yield fixtures do not match expected set")

    return {
        "rows": len(records),
        "unique_products": len(unique_products),
        "best_day": DAY_LABELS[0],
        "best_day_output_value": output_by_day[0],
        "best_day_good_units": units_by_day[0],
        "best_day_margin_over_second": round(day_margin - 1, 4),
        "best_category": "AI Server Boards",
        "best_category_output_value": output_by_category["AI Server Boards"],
        "best_category_good_units": units_by_category["AI Server Boards"],
        "max_downtime_per_line_shift": max_downtime,
        "latest_low_stock_night_count": len(latest_night_low),
        "latest_low_stock_date_only_count": len(latest_any_low),
        "latest_low_stock_rows": [
            {
                "plant": record["plant"],
                "line": record["line"],
                "product": record["product"],
                "stock": record["key_material_stock"],
            }
            for record in latest_night_low
        ],
        "replenishment_fixture": replenishment_by_shift,
        "latest_low_yield_rows": [
            {
                "plant": key[0],
                "line": key[1],
                "product": key[2],
                "yield_percent": round(yield_rate * 100, 2),
            }
            for key, yield_rate in sorted(low_yield)
        ],
        "daily_output_value": {
            DAY_LABELS[index]: value for index, value in sorted(output_by_day.items())
        },
        "category_output_value": dict(sorted(output_by_category.items())),
    }


def _localized_record(record: dict[str, Any], language: str) -> list[Any]:
    locale = LOCALE_DATA[language]
    return [
        locale["dates"][str(record["day_index"])],
        locale["plants"][record["plant"]],
        record["line"],
        locale["shifts"][record["shift"]],
        locale["categories"][record["category"]],
        record["product"],
        record["planned_units"],
        record["good_units"],
        record["defect_units"],
        record["output_value"],
        record["downtime_mins"],
        record["key_material_stock"],
    ]


def _canonicalize_xlsx(output_path: Path) -> None:
    temporary_path = output_path.with_name(f"{output_path.stem}.tmp.xlsx")
    with zipfile.ZipFile(output_path, mode="r") as source:
        entries = [
            (info, source.read(info.filename))
            for info in source.infolist()
        ]

    with zipfile.ZipFile(
        temporary_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as target:
        for source_info, payload in entries:
            if source_info.filename == "docProps/core.xml":
                payload, replacements = re.subn(
                    rb"(<dcterms:modified[^>]*>).*?(</dcterms:modified>)",
                    rb"\g<1>2026-10-15T00:00:00Z\g<2>",
                    payload,
                )
                if replacements != 1:
                    raise AssertionError("Could not canonicalize XLSX modified timestamp")

            target_info = zipfile.ZipInfo(
                source_info.filename,
                date_time=(2026, 12, 2, 0, 0, 0),
            )
            target_info.compress_type = zipfile.ZIP_DEFLATED
            target_info.external_attr = source_info.external_attr
            target_info.internal_attr = source_info.internal_attr
            target_info.create_system = source_info.create_system
            target.writestr(target_info, payload)

    temporary_path.replace(output_path)


def _generate_workbook(
    records: list[dict[str, Any]],
    language: str,
    output_path: Path,
) -> list[tuple[int, ...]]:
    locale = LOCALE_DATA[language]
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = locale["sheet"]
    sheet.freeze_panes = "A2"
    sheet.sheet_view.showGridLines = False

    header_fill = PatternFill("solid", fgColor=NAVY)
    header_font = Font(name="Microsoft JhengHei", bold=True, color="FFFFFF")
    header_alignment = Alignment(horizontal="center", vertical="center")
    body_font = Font(name="Microsoft JhengHei", size=10)

    sheet.append(locale["headers"])
    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = header_alignment
    sheet.row_dimensions[1].height = 24

    numeric_rows: list[tuple[int, ...]] = []
    for record in records:
        values = _localized_record(record, language)
        sheet.append(values)
        numeric_values = tuple(int(values[index]) for index in range(6, 12))
        numeric_rows.append(numeric_values)

    for row in sheet.iter_rows(min_row=2, min_col=1, max_col=12):
        for cell in row:
            cell.font = body_font
            cell.alignment = Alignment(vertical="center")

    for row in range(2, sheet.max_row + 1):
        for column in range(7, 13):
            sheet.cell(row=row, column=column).number_format = "#,##0"

    widths = (13, 20, 14, 12, 28, 47, 15, 13, 13, 17, 16, 21)
    for column_index, width in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(column_index)].width = width

    sheet.auto_filter.ref = f"A1:L{sheet.max_row}"
    workbook.properties.creator = "Tailwind Traders MS-4019 Lab Generator"
    workbook.properties.title = "Peak Ramp Production Data"
    workbook.properties.subject = "Fictional electronics manufacturing training data"
    workbook.properties.description = (
        "Deterministic 2,800-row Peak Shipment Week dataset generated for MS-4019."
    )
    workbook.properties.created = datetime(2026, 10, 15)
    workbook.properties.modified = datetime(2026, 10, 15)
    workbook.save(output_path)
    _canonicalize_xlsx(output_path)

    return numeric_rows


def _validate_workbook(
    output_path: Path,
    language: str,
    expected_numeric_rows: list[tuple[int, ...]],
) -> None:
    workbook = load_workbook(output_path, data_only=True, read_only=False)
    if workbook.sheetnames != [LOCALE_DATA[language]["sheet"]]:
        raise AssertionError(f"{output_path} must contain exactly one localized sheet")
    sheet = workbook[workbook.sheetnames[0]]
    if sheet.max_row != EXPECTED_ROWS + 1 or sheet.max_column != 12:
        raise AssertionError(
            f"{output_path} shape is {sheet.max_row}x{sheet.max_column}, "
            f"expected {EXPECTED_ROWS + 1}x12"
        )
    if sheet.freeze_panes != "A2" or sheet.auto_filter.ref != f"A1:L{EXPECTED_ROWS + 1}":
        raise AssertionError(f"{output_path} freeze pane or autofilter drifted")
    headers = tuple(cell.value for cell in sheet[1])
    if headers != LOCALE_DATA[language]["headers"]:
        raise AssertionError(f"{output_path} localized headers drifted")
    if any("cost" in str(header).lower() or "margin" in str(header).lower() for header in headers):
        raise AssertionError(f"{output_path} must not contain Cost or Margin")

    numeric_rows: list[tuple[int, ...]] = []
    line_category_pairs: dict[tuple[str, str], int] = defaultdict(int)
    downtime_groups: dict[tuple[Any, ...], int] = defaultdict(int)
    for row in sheet.iter_rows(min_row=2, values_only=True):
        numeric_rows.append(tuple(int(row[index]) for index in range(6, 12)))
        line_category_pairs[(row[2], row[4])] += 1
        downtime_groups[(row[0], row[1], row[2], row[3])] += int(row[10])

    if numeric_rows != expected_numeric_rows:
        raise AssertionError(f"{output_path} numeric data drifted from canonical rows")
    if max(downtime_groups.values()) > MAX_DOWNTIME_MINUTES:
        raise AssertionError(f"{output_path} contains a shift above the downtime budget")
    if len(line_category_pairs) != 5:
        raise AssertionError(f"{output_path} must have exactly 5 line/category pairs")
    if output_path.stat().st_size >= 30 * 1024 * 1024:
        raise AssertionError(f"{output_path} exceeds Agent Builder's 30 MB Excel limit")
    workbook.close()


def _pdf_styles(language: str) -> tuple[ParagraphStyle, ParagraphStyle, ParagraphStyle]:
    locale = LOCALE_DATA[language]
    base = getSampleStyleSheet()
    body = ParagraphStyle(
        "body",
        parent=base["BodyText"],
        fontName=locale["pdf_font"],
        fontSize=9.1,
        leading=13.0,
        textColor=colors.HexColor("#1F2937"),
        spaceAfter=7,
        alignment=TA_LEFT,
    )
    heading = ParagraphStyle(
        "heading",
        parent=base["Heading1"],
        fontName=locale["pdf_bold_font"],
        fontSize=15,
        leading=19,
        textColor=colors.HexColor(f"#{NAVY}"),
        spaceAfter=10,
    )
    small = ParagraphStyle(
        "small",
        parent=body,
        fontSize=7.8,
        leading=10.5,
        spaceAfter=0,
    )
    return body, heading, small


def _paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(escape(str(text)).replace("\n", "<br/>"), style)


def _append_table(
    story: list[Any],
    headers: tuple[str, ...],
    rows: tuple[tuple[str, ...], ...],
    widths: tuple[int, ...] | None,
    body_style: ParagraphStyle,
    small_style: ParagraphStyle,
) -> None:
    header_style = ParagraphStyle(
        f"tableHeader-{len(headers)}-{id(rows)}",
        parent=small_style,
        textColor=colors.white,
    )
    data = [
        [_paragraph(header, header_style) for header in headers],
        *[
            [_paragraph(value, small_style) for value in row]
            for row in rows
        ],
    ]
    column_widths = list(widths) if widths else [510 / len(headers)] * len(headers)
    table = Table(
        data,
        colWidths=column_widths,
        repeatRows=1,
        hAlign="LEFT",
    )
    table.setStyle(
        TableStyle(
            (
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(f"#{NAVY}")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), (colors.white, colors.HexColor(f"#{PALE_BLUE}"))),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            )
        )
    )
    story.extend((table, Spacer(1, 7)))


def _pdf_header_footer(
    canvas: Any,
    document: Any,
    language: str,
) -> None:
    locale = LOCALE_DATA[language]
    width, height = A4
    canvas.saveState()
    canvas.setFont(locale["pdf_font"], 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(18 * mm, height - 12 * mm, locale["pdf_company_line"])
    canvas.setStrokeColor(colors.HexColor(f"#{STEEL_BLUE}"))
    canvas.setLineWidth(0.7)
    canvas.line(18 * mm, height - 15 * mm, width - 18 * mm, height - 15 * mm)
    canvas.drawString(18 * mm, 10 * mm, locale["pdf_footer"])
    canvas.drawRightString(width - 18 * mm, 10 * mm, f"{document.page}")
    canvas.restoreState()


def _generate_pdf(language: str, output_path: Path) -> None:
    locale = LOCALE_DATA[language]
    body_style, heading_style, small_style = _pdf_styles(language)
    title_style = ParagraphStyle(
        "coverTitle",
        parent=heading_style,
        fontName=locale["pdf_bold_font"],
        fontSize=22,
        leading=27,
        spaceAfter=16,
    )

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=22 * mm,
        bottomMargin=18 * mm,
        title=locale["pdf_title"],
        author="Tailwind Traders",
        subject="Fictional MS-4019 electronics manufacturing HR guide",
        creator="MS-4019 Electronics Manufacturing Asset Generator",
    )
    story: list[Any] = [
        _paragraph(locale["pdf_title"], title_style),
        _paragraph(locale["pdf_company_line"], body_style),
        Spacer(1, 6),
    ]

    for page_index, page in enumerate(HR_PAGES[language]):
        story.append(_paragraph(page["title"], heading_style))
        for block in page["blocks"]:
            kind = block[0]
            if kind == "p":
                story.append(_paragraph(block[1], body_style))
            elif kind == "bullets":
                for item in block[1]:
                    story.append(_paragraph(f"• {item}", body_style))
            elif kind == "table":
                widths = tuple(block[3]) if len(block) == 4 else None
                _append_table(
                    story,
                    block[1],
                    block[2],
                    widths,
                    body_style,
                    small_style,
                )
            else:
                raise ValueError(f"Unknown PDF block type: {kind}")
        if page_index != len(HR_PAGES[language]) - 1:
            story.append(PageBreak())

    callback = lambda canvas, doc: _pdf_header_footer(canvas, doc, language)
    document.build(story, onFirstPage=callback, onLaterPages=callback)


def _validate_pdf(output_path: Path, language: str) -> None:
    reader = PdfReader(output_path)
    if reader.is_encrypted:
        raise AssertionError(f"{output_path} must not be encrypted")
    if len(reader.pages) != 7:
        raise AssertionError(f"{output_path} has {len(reader.pages)} pages, expected 7")
    metadata_values = reader.metadata or {}
    if any(str(key).lower().startswith("/msip") for key in metadata_values):
        raise AssertionError(f"{output_path} unexpectedly contains MSIP metadata")

    extracted = "\n".join(page.extract_text() or "" for page in reader.pages)
    for required in LOCALE_DATA[language]["pdf_required_text"]:
        if required not in extracted:
            raise AssertionError(f"{output_path} is missing required text: {required}")

    pdf = pypdfium2.PdfDocument(str(output_path))
    try:
        for page_index in range(len(pdf)):
            page = pdf.get_page(page_index)
            bitmap = page.render(scale=0.55)
            image = bitmap.to_pil()
            if image.getbbox() is None:
                raise AssertionError(f"{output_path} page {page_index + 1} rendered blank")
            page.close()
            bitmap.close()
    finally:
        pdf.close()


def _fixed_zip_info(name: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=(2026, 12, 2, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    info.create_system = 3
    return info


def _write_skill_zip(output_path: Path, files: dict[str, str]) -> None:
    with zipfile.ZipFile(
        output_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for name, text in files.items():
            archive.writestr(_fixed_zip_info(name), text.encode("utf-8"))


def _validate_skill_zip(output_path: Path, expected_files: set[str]) -> None:
    with zipfile.ZipFile(output_path) as archive:
        if set(archive.namelist()) != expected_files:
            raise AssertionError(f"{output_path} file list drifted")
        if archive.testzip() is not None:
            raise AssertionError(f"{output_path} is corrupted")
        skill = archive.read("SKILL.md").decode("utf-8")

    if len(skill) >= 20_000:
        raise AssertionError(f"{output_path} SKILL.md exceeds 20,000 characters")
    match = re.match(r"^---\n(.*?)\n---\n", skill, flags=re.DOTALL)
    if not match:
        raise AssertionError(f"{output_path} is missing YAML front matter")
    front_matter = match.group(1)
    if not re.search(r"^name:\s*[a-z0-9-]+$", front_matter, flags=re.MULTILINE):
        raise AssertionError(f"{output_path} name is missing or invalid")
    if not re.search(r"^description:\s*\S", front_matter, flags=re.MULTILINE):
        raise AssertionError(f"{output_path} description is missing")
    if output_path.stat().st_size > 50 * 1024 * 1024:
        raise AssertionError(f"{output_path} exceeds Agent Builder's 50 MB limit")


def _generate_assets() -> dict[str, Any]:
    _check_versions()
    _preflight_fonts()
    reportlab.rl_config.invariant = 1
    _register_fonts()

    records = _build_records()
    ground_truth = _validate_records(records)

    hr_output = OUTPUT_ROOT / "session-1-ask-hr"
    analyst_output = OUTPUT_ROOT / "session-1-factory-performance-analyst"
    numeric_rows_by_language: dict[str, list[tuple[int, ...]]] = {}

    for language in LANGUAGES:
        language_hr = hr_output / language
        language_analyst = analyst_output / language
        language_hr.mkdir(parents=True, exist_ok=True)
        language_analyst.mkdir(parents=True, exist_ok=True)

        workbook_path = language_analyst / "Peak-Ramp-Production-Data.xlsx"
        numeric_rows_by_language[language] = _generate_workbook(
            records,
            language,
            workbook_path,
        )
        _validate_workbook(workbook_path, language, numeric_rows_by_language[language])

        pdf_path = language_hr / "Employee-Leave-and-Benefits-Guide.pdf"
        _generate_pdf(language, pdf_path)
        _validate_pdf(pdf_path, language)

        leave_zip = language_hr / "leave-request-drafter-skill.zip"
        _write_skill_zip(leave_zip, {"SKILL.md": LEAVE_SKILLS[language]})
        _validate_skill_zip(leave_zip, {"SKILL.md"})

        flash_zip = language_analyst / "daily-production-flash-report-skill.zip"
        _write_skill_zip(
            flash_zip,
            {
                "SKILL.md": FLASH_SKILLS[language],
                "flash-report-template.md": FLASH_TEMPLATES[language],
            },
        )
        _validate_skill_zip(flash_zip, {"SKILL.md", "flash-report-template.md"})

    canonical_numeric_rows = numeric_rows_by_language["en"]
    for language in ("zh-tw", "zh-cn"):
        if numeric_rows_by_language[language] != canonical_numeric_rows:
            raise AssertionError(f"{language} workbook numeric parity check failed")

    asset_paths = [
        *hr_output.glob("**/*.pdf"),
        *hr_output.glob("**/*.zip"),
        *analyst_output.glob("**/*.xlsx"),
        *analyst_output.glob("**/*.zip"),
    ]
    if len(asset_paths) != 12:
        raise AssertionError(f"Expected 12 generated assets, got {len(asset_paths)}")

    return {
        "seed": SEED,
        "packages": {
            package: version
            for package, version in EXPECTED_VERSIONS.items()
        },
        "ground_truth": ground_truth,
        "assets": [
            {
                "path": str(path.relative_to(ROOT)),
                "bytes": path.stat().st_size,
            }
            for path in sorted(asset_paths)
        ],
    }


if __name__ == "__main__":
    summary = _generate_assets()
    print(json.dumps(summary, ensure_ascii=False, indent=2))
