#!/usr/bin/env python3
# /// script
# requires-python = "==3.12.13"
# dependencies = [
#   "openpyxl==3.1.5",
#   "pypdf==7.1.1",
#   "pypdfium2==5.15.2",
#   "python-docx==1.2.0",
#   "reportlab==5.1.2",
# ]
# ///

from __future__ import annotations

import hashlib
import json
import random
import re
import statistics
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from importlib import metadata
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

import openpyxl
import pypdf
import pypdfium2
import reportlab
from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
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
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("en", "zh-tw", "zh-cn")
RETAIL_ROOT = ROOT / "docs" / "retail"
MFG_ROOT = ROOT / "docs" / "electronics-manufacturing"
FIXED_DATETIME = datetime(2026, 12, 3)
FIXED_ZIP_TIME = (2026, 12, 3, 0, 0, 0)
EXPECTED_ROWS = 360
NAVY = "1F4E79"
BLUE = "2B6CB0"
PALE_BLUE = "EAF2F8"

EXPECTED_VERSIONS = {
    "openpyxl": "3.1.5",
    "pypdf": "7.1.1",
    "pypdfium2": "5.15.2",
    "python-docx": "1.2.0",
    "reportlab": "5.1.2",
}
EXPECTED_PYTHON = (3, 12, 13)
FONT_PATHS = {
    "zh-tw": Path(r"C:\Windows\Fonts\msjh.ttc"),
    "zh-tw-bold": Path(r"C:\Windows\Fonts\msjhbd.ttc"),
    "zh-cn": Path(r"C:\Windows\Fonts\msyh.ttc"),
    "zh-cn-bold": Path(r"C:\Windows\Fonts\msyhbd.ttc"),
}

STORES = (
    ("S01", "North"),
    ("S02", "North"),
    ("S03", "North"),
    ("S04", "Central"),
    ("S05", "Central"),
    ("S06", "Central"),
    ("S07", "South"),
    ("S08", "South"),
    ("S09", "South"),
    ("S10", "East"),
    ("S11", "East"),
    ("S12", "East"),
)

CHANNELS = ("In-store", "Click & Collect", "Online")
MEMBER_TIERS = ("Blue", "Gold", "Platinum")
RETAIL_COMMENT_TYPES = (
    "friendly_service",
    "checkout_wait",
    "pickup_delay",
    "staff_low",
    "loyalty_points",
)

LOCALE_DATA: dict[str, dict[str, Any]] = {
    "en": {
        "excel_font": "Aptos",
        "pdf_font": "Helvetica",
        "pdf_bold_font": "Helvetica-Bold",
        "docx_font": "Aptos",
        "regions": {
            "North": "North",
            "Central": "Central",
            "South": "South",
            "East": "East",
        },
        "channels": {value: value for value in CHANNELS},
        "member_tiers": {value: value for value in MEMBER_TIERS},
        "retail_headers": (
            "Response ID",
            "Survey Date",
            "Store Code",
            "Region",
            "Shopping Channel",
            "Member Tier",
            "Checkout Wait Minutes",
            "Purchase Amount",
            "Product Rating",
            "Staff Helpfulness",
            "Pickup Experience",
            "Overall Satisfaction",
            "Customer Comment",
        ),
        "retail_sheet": "Survey Responses",
        "retail_comments": {
            "friendly_service": "Friendly advice and a clear explanation of member benefits.",
            "checkout_wait": "The checkout queue was longer than expected and the wait felt unclear.",
            "pickup_delay": "The Click & Collect handoff was delayed and the order was not ready.",
            "staff_low": "Staff were busy and I had to ask twice for help.",
            "loyalty_points": "I liked the member points, but the e-coupon exclusions were confusing.",
        },
        "mfg_headers": (
            "Audit ID",
            "Audit Month",
            "Plant",
            "Line Code",
            "Product Category",
            "Supplier",
            "Lots Inspected",
            "Rejected Lots",
            "Defect PPM",
            "On-Time Delivery %",
            "Lead-Time Variance Days",
            "IQC Notes",
        ),
        "mfg_sheet": "Q3 IQC and Delivery",
        "plants": {
            "TW-N1": "TW-N1 Taoyuan",
            "TW-C2": "TW-C2 Hsinchu",
            "TW-S3": "TW-S3 Kaohsiung",
            "MY-P4": "MY-P4 Penang",
        },
        "categories": {
            "AI Server Boards": "AI Server Boards",
            "5G & Networking": "5G & Networking",
            "Industrial Power": "Industrial Power",
            "Automotive Electronics": "Automotive Electronics",
            "Edge & IoT Devices": "Edge & IoT Devices",
        },
        "months": {
            "Jul": "2026-07",
            "Aug": "2026-08",
            "Sep": "2026-09",
        },
        "mfg_notes": {
            "stable": "Lot accepted; measurement results are within the agreed control plan.",
            "iqc_containment": "IQC containment required; repeat inspection found elevated incoming defects.",
            "lens": "VanguardOptics lens coating variation increased in September; quarantine and 8D follow-up required.",
            "late": "Delivery missed the committed window; the shortage plan and supplier recovery date need confirmation.",
            "documentation": "Documents were complete, but the lot traceability label did not match the ASN scan.",
        },
    },
    "zh-tw": {
        "excel_font": "Microsoft JhengHei",
        "pdf_font": "MSJH",
        "pdf_bold_font": "MSJH-Bold",
        "docx_font": "Microsoft JhengHei",
        "regions": {
            "North": "北區",
            "Central": "中區",
            "South": "南區",
            "East": "東區",
        },
        "channels": {
            "In-store": "門市購物",
            "Click & Collect": "線上下單門市取貨",
            "Online": "線上購物",
        },
        "member_tiers": {
            "Blue": "藍卡",
            "Gold": "金卡",
            "Platinum": "白金卡",
        },
        "retail_headers": (
            "回覆編號",
            "調查日期",
            "門市代碼",
            "區域",
            "購物通路",
            "會員等級",
            "結帳等待分鐘",
            "消費金額",
            "產品評分",
            "服務人員協助",
            "取貨體驗",
            "整體滿意度",
            "顧客留言",
        ),
        "retail_sheet": "顧客問卷回覆",
        "retail_comments": {
            "friendly_service": "門市人員建議很友善，也清楚說明會員權益。",
            "checkout_wait": "結帳排隊比預期久，等候狀態也不清楚。",
            "pickup_delay": "線上下單門市取貨延誤，抵達時訂單還沒備妥。",
            "staff_low": "人員忙碌，我需要詢問兩次才得到協助。",
            "loyalty_points": "喜歡會員點數，但電子優惠券排除項目不夠清楚。",
        },
        "mfg_headers": (
            "稽核編號",
            "稽核月份",
            "廠區",
            "產線代碼",
            "產品類別",
            "供應商",
            "檢驗批數",
            "退貨批數",
            "不良 PPM",
            "準時達交率 %",
            "交期偏差天數",
            "IQC 備註",
        ),
        "mfg_sheet": "Q3 IQC 與交期",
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
        "months": {
            "Jul": "2026-07",
            "Aug": "2026-08",
            "Sep": "2026-09",
        },
        "mfg_notes": {
            "stable": "批次放行；量測結果符合約定的控制計畫。",
            "iqc_containment": "須啟動 IQC 圍堵；複驗發現來料不良升高。",
            "lens": "VanguardOptics 鏡片鍍膜在 9 月變異增加；需隔離並啟動 8D 追蹤。",
            "late": "交期超出承諾窗口；需確認缺料計畫與供應商恢復日期。",
            "documentation": "文件齊全，但批次追溯標籤與 ASN 掃描不一致。",
        },
    },
    "zh-cn": {
        "excel_font": "Microsoft YaHei",
        "pdf_font": "MSYH",
        "pdf_bold_font": "MSYH-Bold",
        "docx_font": "Microsoft YaHei",
        "regions": {
            "North": "北区",
            "Central": "中区",
            "South": "南区",
            "East": "东区",
        },
        "channels": {
            "In-store": "门店购物",
            "Click & Collect": "线上下单门店取货",
            "Online": "线上购物",
        },
        "member_tiers": {
            "Blue": "蓝卡",
            "Gold": "金卡",
            "Platinum": "白金卡",
        },
        "retail_headers": (
            "回复编号",
            "调查日期",
            "门店代码",
            "区域",
            "购物渠道",
            "会员等级",
            "结账等待分钟",
            "消费金额",
            "产品评分",
            "服务人员协助",
            "取货体验",
            "整体满意度",
            "顾客留言",
        ),
        "retail_sheet": "顾客问卷回复",
        "retail_comments": {
            "friendly_service": "门店人员建议友善，也清楚说明了会员权益。",
            "checkout_wait": "结账排队比预期久，等待状态也不清楚。",
            "pickup_delay": "线上下单门店取货延迟，到店时订单尚未备好。",
            "staff_low": "人员繁忙，我需要询问两次才得到帮助。",
            "loyalty_points": "喜欢会员积分，但电子优惠券排除项不够清楚。",
        },
        "mfg_headers": (
            "审核编号",
            "审核月份",
            "厂区",
            "产线代码",
            "产品类别",
            "供应商",
            "检验批数",
            "退货批数",
            "不良 PPM",
            "准时交付率 %",
            "交期偏差天数",
            "IQC 备注",
        ),
        "mfg_sheet": "Q3 IQC 与交期",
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
        "months": {
            "Jul": "2026-07",
            "Aug": "2026-08",
            "Sep": "2026-09",
        },
        "mfg_notes": {
            "stable": "批次放行；测量结果符合约定的控制计划。",
            "iqc_containment": "需启动 IQC 围堵；复验发现来料不良升高。",
            "lens": "VanguardOptics 镜片镀膜在 9 月变异增加；需隔离并启动 8D 跟进。",
            "late": "交期超出承诺窗口；需确认缺料计划与供应商恢复日期。",
            "documentation": "文件齐全，但批次追溯标签与 ASN 扫描不一致。",
        },
    },
}

MFG_LINES = (
    ("L1-SRV", "AI Server Boards", ("ApexCore", "SummitSilicon")),
    ("L2-NET", "5G & Networking", ("VanguardOptics", "NovaLink")),
    ("L3-PWR", "Industrial Power", ("TitanPower", "DeltaMagnetics")),
    ("L4-AUT", "Automotive Electronics", ("NovaCap", "AegisControl")),
    ("L5-EDG", "Edge & IoT Devices", ("MeridianSensors", "FieldEdge")),
)

SUPPLIER_PROFILES = {
    "ApexCore": (720, 92.0, 0.8),
    "SummitSilicon": (980, 89.0, 1.6),
    "VanguardOptics": (2_050, 87.0, 3.0),
    "NovaLink": (860, 91.0, 1.2),
    "TitanPower": (1_020, 88.0, 2.1),
    "DeltaMagnetics": (650, 94.0, 0.4),
    "NovaCap": (1_180, 68.0, 9.0),
    "AegisControl": (790, 90.0, 1.3),
    "MeridianSensors": (930, 91.0, 1.0),
    "FieldEdge": (740, 93.0, 0.6),
}


def _check_versions() -> None:
    current_python = tuple(__import__("sys").version_info[:3])
    if current_python != EXPECTED_PYTHON:
        raise AssertionError(f"Run with CPython 3.12.13, not {current_python}")
    mismatches = {
        package: (metadata.version(package), expected)
        for package, expected in EXPECTED_VERSIONS.items()
        if metadata.version(package) != expected
    }
    if mismatches:
        raise AssertionError(f"Package version mismatch: {mismatches}")


def _preflight_fonts() -> None:
    missing = [str(path) for path in FONT_PATHS.values() if not path.exists()]
    if missing:
        raise FileNotFoundError(f"Required Windows fonts missing: {missing}")


def _register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("MSJH", str(FONT_PATHS["zh-tw"]), subfontIndex=0))
    pdfmetrics.registerFont(
        TTFont("MSJH-Bold", str(FONT_PATHS["zh-tw-bold"]), subfontIndex=0)
    )
    pdfmetrics.registerFont(TTFont("MSYH", str(FONT_PATHS["zh-cn"]), subfontIndex=0))
    pdfmetrics.registerFont(
        TTFont("MSYH-Bold", str(FONT_PATHS["zh-cn-bold"]), subfontIndex=0)
    )


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def _pearson(xs: list[float], ys: list[float]) -> float:
    return statistics.correlation(xs, ys)


def _build_retail_records() -> list[dict[str, Any]]:
    rng = random.Random(40191)
    records: list[dict[str, Any]] = []
    response_number = 1

    for store, region in STORES:
        for sample in range(30):
            roll = rng.random()
            channel = (
                "Click & Collect"
                if roll < 0.36
                else "In-store"
                if roll < 0.84
                else "Online"
            )
            tier_roll = rng.random()
            member_tier = "Platinum" if tier_roll < 0.18 else "Gold" if tier_roll < 0.57 else "Blue"
            if channel == "Click & Collect":
                wait = max(4, round(rng.gauss(22.5, 6.0)))
            elif channel == "In-store":
                wait = max(1, round(rng.gauss(11.0, 3.8)))
            else:
                wait = max(0, round(rng.gauss(3.0, 1.8)))

            product_rating = int(round(_clamp(rng.gauss(4.35, 0.45), 1, 5)))
            store_load = {"S06": -0.45, "S07": -0.30}.get(store, 0.0)
            staff_rating = int(
                round(_clamp(rng.gauss(4.15 + store_load, 0.55), 1, 5))
            )
            channel_pickup = {
                "Click & Collect": 2.35 + rng.gauss(0, 0.55),
                "In-store": 4.25 + rng.gauss(0, 0.40),
                "Online": 3.85 + rng.gauss(0, 0.45),
            }[channel]
            pickup_rating = int(round(_clamp(channel_pickup, 1, 5)))
            overall = int(
                round(
                    _clamp(
                        4.65
                        - wait * 0.045
                        + (pickup_rating - 3.5) * 0.24
                        + store_load * 0.5
                        + rng.gauss(0, 0.30),
                        1,
                        5,
                    )
                )
            )

            if channel == "Click & Collect" and (pickup_rating <= 3 or wait >= 20):
                comment_type = "pickup_delay" if rng.random() < 0.76 else "checkout_wait"
            elif staff_rating <= 3:
                comment_type = "staff_low"
            elif wait >= 15:
                comment_type = "checkout_wait"
            elif member_tier == "Platinum" and sample % 5 == 0:
                comment_type = "loyalty_points"
            else:
                comment_type = "friendly_service"

            base_amount = {"Blue": 150, "Gold": 230, "Platinum": 360}[member_tier]
            purchase_amount = max(38, round(rng.gauss(base_amount, base_amount * 0.32), -1))
            survey_day = 1 + ((sample + STORES.index((store, region))) % 20)
            records.append(
                {
                    "response_id": f"R{response_number:03d}",
                    "survey_date": f"2026-04-{survey_day:02d}",
                    "store": store,
                    "region": region,
                    "channel": channel,
                    "member_tier": member_tier,
                    "wait_minutes": wait,
                    "purchase_amount": int(purchase_amount),
                    "product_rating": product_rating,
                    "staff_helpfulness": staff_rating,
                    "pickup_experience": pickup_rating,
                    "overall_satisfaction": overall,
                    "comment_type": comment_type,
                }
            )
            response_number += 1

    return records


def _build_mfg_records() -> list[dict[str, Any]]:
    rng = random.Random(40192)
    plant_factor = {
        "TW-N1": 0.96,
        "TW-C2": 1.05,
        "TW-S3": 1.02,
        "MY-P4": 0.97,
    }
    records: list[dict[str, Any]] = []
    audit_number = 1

    for month_index, month in enumerate(("Jul", "Aug", "Sep")):
        for plant in plant_factor:
            for line_code, category, suppliers in MFG_LINES:
                for supplier in suppliers:
                    for repeat in range(3):
                        base_ppm, base_otd, base_delay = SUPPLIER_PROFILES[supplier]
                        special_trend = (
                            month_index * 1_250
                            if supplier == "VanguardOptics"
                            else month_index * 45
                        )
                        ppm = int(
                            round(
                                max(
                                    120,
                                    base_ppm * plant_factor[plant]
                                    + special_trend
                                    + rng.gauss(0, 185),
                                )
                            )
                        )
                        delay = _clamp(
                            base_delay
                            + (1.4 if supplier == "NovaCap" and month_index == 2 else 0)
                            + month_index * 0.12
                            + rng.gauss(0, 0.85),
                            -2,
                            15,
                        )
                        otd = _clamp(
                            base_otd
                            - delay * 0.72
                            - month_index * 0.25
                            + rng.gauss(0, 2.2),
                            45,
                            100,
                        )
                        lots_inspected = rng.randint(24, 58)
                        reject_rate = _clamp(ppm / 100_000 + rng.uniform(-0.012, 0.012), 0.01, 0.09)
                        rejected_lots = min(
                            lots_inspected,
                            max(0, round(lots_inspected * reject_rate)),
                        )
                        if supplier == "VanguardOptics" and month == "Sep":
                            note_type = "lens"
                        elif delay > 6.5:
                            note_type = "late"
                        elif ppm >= 2_500:
                            note_type = "iqc_containment"
                        elif repeat == 1 and rng.random() < 0.42:
                            note_type = "documentation"
                        else:
                            note_type = "stable"

                        records.append(
                            {
                                "audit_id": f"IQC-{audit_number:04d}",
                                "month": month,
                                "plant": plant,
                                "line_code": line_code,
                                "category": category,
                                "supplier": supplier,
                                "lots_inspected": lots_inspected,
                                "rejected_lots": rejected_lots,
                                "defect_ppm": ppm,
                                "otd_percent": round(otd, 1),
                                "lead_variance_days": round(delay, 1),
                                "note_type": note_type,
                            }
                        )
                        audit_number += 1

    return records


def _localized_retail_row(record: dict[str, Any], language: str) -> list[Any]:
    locale = LOCALE_DATA[language]
    return [
        record["response_id"],
        record["survey_date"],
        record["store"],
        locale["regions"][record["region"]],
        locale["channels"][record["channel"]],
        locale["member_tiers"][record["member_tier"]],
        record["wait_minutes"],
        record["purchase_amount"],
        record["product_rating"],
        record["staff_helpfulness"],
        record["pickup_experience"],
        record["overall_satisfaction"],
        locale["retail_comments"][record["comment_type"]],
    ]


def _localized_mfg_row(record: dict[str, Any], language: str) -> list[Any]:
    locale = LOCALE_DATA[language]
    return [
        record["audit_id"],
        locale["months"][record["month"]],
        locale["plants"][record["plant"]],
        record["line_code"],
        locale["categories"][record["category"]],
        record["supplier"],
        record["lots_inspected"],
        record["rejected_lots"],
        record["defect_ppm"],
        record["otd_percent"],
        record["lead_variance_days"],
        locale["mfg_notes"][record["note_type"]],
    ]


def _canonicalize_office_file(output_path: Path, replace_modified_timestamp: bool) -> None:
    temporary_path = output_path.with_name(f"{output_path.stem}.canonical{output_path.suffix}")
    with zipfile.ZipFile(output_path, mode="r") as source:
        entries = sorted(
            ((info.filename, info, source.read(info.filename)) for info in source.infolist()),
            key=lambda item: item[0],
        )

    with zipfile.ZipFile(
        temporary_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as target:
        for filename, source_info, payload in entries:
            if replace_modified_timestamp and filename == "docProps/core.xml":
                payload, replacements = re.subn(
                    rb"(<dcterms:modified[^>]*>).*?(</dcterms:modified>)",
                    rb"\g<1>2026-12-03T00:00:00Z\g<2>",
                    payload,
                )
                if replacements != 1:
                    raise AssertionError("Could not canonicalize Office modified timestamp")

            target_info = zipfile.ZipInfo(filename, date_time=FIXED_ZIP_TIME)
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
    track: str,
) -> list[tuple[Any, ...]]:
    locale = LOCALE_DATA[language]
    workbook = Workbook()
    workbook.properties.creator = "Tailwind Traders MS-4019 Lab Generator"
    workbook.properties.lastModifiedBy = "Tailwind Traders MS-4019 Lab Generator"
    workbook.properties.created = FIXED_DATETIME
    workbook.properties.modified = FIXED_DATETIME
    sheet = workbook.active

    if track == "retail":
        sheet.title = locale["retail_sheet"]
        headers = locale["retail_headers"]
        rows = [_localized_retail_row(record, language) for record in records]
        numeric_indexes = range(6, 12)
        widths = (15, 14, 14, 13, 22, 15, 21, 17, 15, 21, 18, 20, 68)
        workbook.properties.title = "Tailwind Rewards Customer Feedback and Loyalty Survey"
        workbook.properties.subject = "Fictional retail prebuilt-agent training data"
    else:
        sheet.title = locale["mfg_sheet"]
        headers = locale["mfg_headers"]
        rows = [_localized_mfg_row(record, language) for record in records]
        numeric_indexes = range(6, 11)
        widths = (15, 15, 22, 15, 28, 23, 16, 16, 15, 20, 22, 74)
        workbook.properties.title = "Q3 Supplier Quality and Delivery Audit"
        workbook.properties.subject = "Fictional manufacturing prebuilt-agent training data"

    sheet.freeze_panes = "A2"
    sheet.sheet_view.showGridLines = False
    sheet.append(headers)
    header_fill = PatternFill("solid", fgColor=NAVY)
    header_font = Font(name=locale["excel_font"], bold=True, color="FFFFFF")
    body_font = Font(name=locale["excel_font"], size=10)

    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    sheet.row_dimensions[1].height = 26

    numeric_rows: list[tuple[Any, ...]] = []
    for values in rows:
        sheet.append(values)
        numeric_rows.append(tuple(values[index] for index in numeric_indexes))
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            cell.font = body_font
            cell.alignment = Alignment(vertical="top", wrap_text=cell.column == len(headers))

    for row_index in range(2, sheet.max_row + 1):
        for column_index in numeric_indexes:
            cell = sheet.cell(row=row_index, column=column_index + 1)
            cell.number_format = "#,##0.0" if isinstance(cell.value, float) else "#,##0"

    for column_index, width in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(column_index)].width = width
    sheet.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{sheet.max_row}"
    workbook.save(output_path)
    _canonicalize_office_file(output_path, replace_modified_timestamp=True)
    return numeric_rows


def _validate_workbook(
    output_path: Path,
    language: str,
    track: str,
    expected_numeric_rows: list[tuple[Any, ...]],
) -> None:
    locale = LOCALE_DATA[language]
    expected_headers = locale["retail_headers"] if track == "retail" else locale["mfg_headers"]
    expected_sheet = locale["retail_sheet"] if track == "retail" else locale["mfg_sheet"]
    expected_columns = len(expected_headers)
    workbook = load_workbook(output_path, data_only=True, read_only=False)
    if workbook.sheetnames != [expected_sheet]:
        raise AssertionError(f"{output_path} has wrong sheet name: {workbook.sheetnames}")
    sheet = workbook[expected_sheet]
    if sheet.max_row != EXPECTED_ROWS + 1 or sheet.max_column != expected_columns:
        raise AssertionError(
            f"{output_path} shape {sheet.max_row}x{sheet.max_column} "
            f"does not match {EXPECTED_ROWS + 1}x{expected_columns}"
        )
    if tuple(cell.value for cell in sheet[1]) != expected_headers:
        raise AssertionError(f"{output_path} localized headers drifted")
    if sheet.freeze_panes != "A2":
        raise AssertionError(f"{output_path} freeze pane drifted")

    numeric_indexes = range(6, 12) if track == "retail" else range(6, 11)
    observed_numeric_rows = [
        tuple(row[index] for index in numeric_indexes)
        for row in sheet.iter_rows(min_row=2, values_only=True)
    ]
    if observed_numeric_rows != expected_numeric_rows:
        raise AssertionError(f"{output_path} numeric parity check failed")
    if sheet.auto_filter.ref != f"A1:{get_column_letter(expected_columns)}{sheet.max_row}":
        raise AssertionError(f"{output_path} autofilter drifted")


RESEARCH_CONTENT = {
    "retail": {
        "en": (
            "Retail Omnichannel and Loyalty Briefing Pack",
            (
                (
                    "1. Executive brief",
                    "Tailwind Traders is preparing for Mega Sale Week on 1–7 December. This fictional internal briefing combines a spring pilot across all 12 stores with planning notes for the holiday campaign.",
                    "The pilot goal was not to prove that one channel is best. It was to identify where store capacity, member communication and fulfilment design need to change before a peak week.",
                    "Internal source R-INT-01. Prepared by Trading & Merchandising and Store Operations.",
                ),
                (
                    "2. Store readiness notes",
                    "S06 and S07 had the highest concentration of delayed pickup orders. Both stores also reported that staff learned about the campaign cut-off after the customer message had already gone live.",
                    "Recommended readiness actions are: publish a single exclusion list, reserve pickup slots by hour, and give store managers an escalation path for coupon conflicts.",
                    "Internal source R-INT-02. These observations are fictional and must not be treated as real policy.",
                ),
                (
                    "3. Member and fulfilment signals",
                    "Gold and Platinum members valued early access, but the pickup promise created a stronger service commitment than the stores could always keep.",
                    "A 2-hour promise may be feasible for S01–S05, while S06–S12 need staged capacity, clearer ready-for-pickup messages, and a stop-sell threshold.",
                    "Internal source R-INT-03. Decision owner: Customer Experience Director.",
                ),
                (
                    "4. Decisions for the Mega Sale design",
                    "Option A: a 24-hour Platinum presale with no pickup guarantee. Option B: presale plus a 2-hour pickup service at selected stores. Option C: no presale, but reserve limited same-day capacity for all members.",
                    "Decision criteria include customer satisfaction, store labour load, inventory exposure, coupon stacking disputes, and Finance approval for promotion cost.",
                    "Internal source R-INT-04. Open questions: eligibility, exclusions, store capacity, and cancellation policy.",
                ),
                (
                    "5. Fictional external benchmark excerpt",
                    "LAB-BENCH-01: In the fictional 2026 Omnichannel Readiness Study, retail teams that published a 24-hour pickup-capacity forecast had 18% fewer missed customer promises than teams using end-of-day totals.",
                    "LAB-BENCH-02: The same fictional study found that loyalty campaigns with a plain-language exclusion checklist had 22% fewer coupon escalation cases.",
                    "These benchmark excerpts exist only inside this PDF for Researcher practice. They are not real research citations and must be labelled as fictional external training sources.",
                ),
            ),
        ),
        "zh-tw": (
            "零售全通路與會員整備簡報",
            (
                (
                    "1. 執行摘要",
                    "Tailwind Traders 正為 12 月 1–7 日的 Mega Sale Week 做準備。本份虛構內部簡報彙整 12 間門市春季試點與旺季籌備紀錄。",
                    "試點目的不是證明某一個通路最好，而是找出門市產能、會員溝通與取貨設計在尖峰前需要調整的地方。",
                    "內部來源 R-INT-01；由 Trading & Merchandising 與 Store Operations 編製。",
                ),
                (
                    "2. 門市整備紀錄",
                    "S06 與 S07 的延遲取貨訂單比例最高；兩店也表示顧客訊息已發出後，員工才收到活動截單規則。",
                    "建議整備動作：發布單一排除清單、按小時保留取貨量、建立優惠券衝突升級路徑。",
                    "內部來源 R-INT-02；內容均為虛構，不得視為正式公司政策。",
                ),
                (
                    "3. 會員與履約訊號",
                    "金卡與白金卡會員重視搶先購，但「取貨承諾」使門市負擔比預期更重。",
                    "2 小時取貨承諾可能只適合 S01–S05；S06–S12 需要分階段產能、清楚的取貨通知與停售門檻。",
                    "內部來源 R-INT-03；決策負責人：Customer Experience Director。",
                ),
                (
                    "4. Mega Sale 設計決策",
                    "選項 A：白金會員提前 24 小時，不承諾取貨時效。選項 B：限店搶先購並提供 2 小時取貨。選項 C：不搶先購，但為所有會員保留同日有限量取貨。",
                    "決策條件包括滿意度、門市人力、庫存曝險、優惠券疊加爭議與財務核准。",
                    "內部來源 R-INT-04；待決定事項：資格、排除項目、門市產能與取消規則。",
                ),
                (
                    "5. 虛構外部基準摘錄",
                    "LAB-BENCH-01：虛構 2026 全通路整備研究顯示，發布 24 小時取貨產能預測的門市，未兌現承諾比例比只看日終總量的團隊低 18%。",
                    "LAB-BENCH-02：同一虛構研究顯示，會員活動附上白話排除條款檢核表後，優惠券升級案件少 22%。",
                    "本段只存在於此 PDF 內，專供 Researcher 練習；不是實際研究引用，產出時必須標示為虛構外部訓練來源。",
                ),
            ),
        ),
        "zh-cn": (
            "零售全渠道与会员筹备简报",
            (
                (
                    "1. 执行摘要",
                    "Tailwind Traders 正为 12 月 1–7 日的 Mega Sale Week 做准备。本份虚构内部简报汇整了 12 家门店春季试点与旺季筹备记录。",
                    "试点目的不是证明某个渠道最好，而是找出门店产能、会员沟通与取货设计在高峰前需要调整的地方。",
                    "内部来源 R-INT-01；由 Trading & Merchandising 与 Store Operations 编制。",
                ),
                (
                    "2. 门店筹备记录",
                    "S06 与 S07 的延迟取货订单比例最高；两店也表示客户消息已发出后，员工才收到活动截单规则。",
                    "建议筹备动作：发布单一排除清单、按小时预留取货量、建立优惠券冲突升级路径。",
                    "内部来源 R-INT-02；内容均为虚构，不得视为正式公司政策。",
                ),
                (
                    "3. 会员与履约信号",
                    "金卡与白金卡会员重视抢先购，但“取货承诺”使门店负担高于预期。",
                    "2 小时取货承诺可能只适合 S01–S05；S06–S12 需要分阶段产能、清楚的取货通知与停售阈值。",
                    "内部来源 R-INT-03；决策负责人：Customer Experience Director。",
                ),
                (
                    "4. Mega Sale 设计决策",
                    "选项 A：白金会员提前 24 小时，不承诺取货时效。选项 B：限店抢先购并提供 2 小时取货。选项 C：不抢先购，但为所有会员保留同日有限量取货。",
                    "决策条件包括满意度、门店人力、库存风险、优惠券叠加争议与财务批准。",
                    "内部来源 R-INT-04；待决定事项：资格、排除项目、门店产能与取消规则。",
                ),
                (
                    "5. 虚构外部基准摘录",
                    "LAB-BENCH-01：虚构 2026 全渠道筹备研究显示，发布 24 小时取货产能预测的门店，未兑现承诺比例比只看日终总量的团队低 18%。",
                    "LAB-BENCH-02：同一虚构研究显示，会员活动附上通俗易懂的排除条款清单后，优惠券升级案件少 22%。",
                    "本段只存在于此 PDF 内，供 Researcher 练习；不是实际研究引用，产出时必须标示为虚构外部训练来源。",
                ),
            ),
        ),
    },
    "mfg": {
        "en": (
            "Q4 AI Server and Automotive Ramp Briefing Pack",
            (
                (
                    "1. Executive brief",
                    "Tailwind Traders is preparing four FATP plants for Peak Shipment Week on 15–21 October. The fictional briefing combines Q3 IQC trends, line-change readiness and supplier risk for L1-SRV through L5-EDG.",
                    "The highest attention items are VanguardOptics coating variation on L2-NET, NovaCap delivery recovery on L4-AUT, and the 12–14 October window for line change, training and material kitting.",
                    "Internal source M-INT-01. Prepared by Supply Quality, IE and Operations.",
                ),
                (
                    "2. Cross-plant readiness",
                    "TW-N1 and TW-C2 carry most AI server demand. TW-S3 and MY-P4 are expected to absorb automotive and edge-device mix changes.",
                    "The night-shift changeover needs a named owner at every plant, a go/no-go check at 20:00, and one-page handoff notes that separate confirmed facts from assumptions.",
                    "Internal source M-INT-02. Engineering and plant leaders retain final approval.",
                ),
                (
                    "3. Quality and material risks",
                    "VanguardOptics incoming PPM increased through September. A quarantine lot, supplier 8D, and a second-source qualification decision are required before peak week.",
                    "NovaCap delivery windows show repeated slippage on automotive parts. The approved response is a material recovery plan, not an unapproved schedule promise to the customer.",
                    "Internal source M-INT-03. MES and ERP details are not contained in this file.",
                ),
                (
                    "4. Ramp design decisions",
                    "Option A: wait for full supplier recovery and protect yield. Option B: run a controlled two-plant AOI pilot and retain 100% verification. Option C: split the pilot between TW-C2 and MY-P4 with stop gates for false rejects and downtime.",
                    "Decision criteria include yield, quality escape risk, night-shift training load, equipment capacity, changeover duration, and Capital approval.",
                    "Internal source M-INT-04. No claim in this briefing replaces qualification evidence or customer approval.",
                ),
                (
                    "5. Fictional external benchmark excerpt",
                    "LAB-BENCH-M01: In the fictional 2026 EMS Ramp Study, dual-source launches that used a written stop/go gate reduced peak-week line restarts by 17%.",
                    "LAB-BENCH-M02: The same fictional study found that supplier recovery reviews using one common PPM and OTD definition cut status-meeting time by 31%.",
                    "These benchmark excerpts exist only inside this PDF for Researcher practice. They are not real engineering, regulatory or supplier performance citations.",
                ),
            ),
        ),
        "zh-tw": (
            "Q4 AI 伺服器與車用電子量產整備簡報",
            (
                (
                    "1. 執行摘要",
                    "Tailwind Traders 正為 10 月 15–21 日 Peak Shipment Week 準備 4 座 FATP 廠。這份虛構簡報彙整 Q3 IQC 趨勢、換線整備與 L1-SRV 至 L5-EDG 供應商風險。",
                    "重點為 L2-NET 的 VanguardOptics 鍍膜變異、L4-AUT 的 NovaCap 交期恢復，以及 10 月 12–14 日的換線、訓練與備料窗口。",
                    "內部來源 M-INT-01；由 Supplier Quality、IE 與 Operations 編製。",
                ),
                (
                    "2. 跨廠整備",
                    "TW-N1 與 TW-C2 承擔大部分 AI 伺服器需求；TW-S3 與 MY-P4 預計吸收車用與邊緣產品組合變化。",
                    "夜班換線需在每座廠有具名負責人、20:00 go/no-go 檢核，以及區分確認事實與假設的一頁交接紀錄。",
                    "內部來源 M-INT-02；工程與廠區主管保留最終核准權。",
                ),
                (
                    "3. 品質與料況風險",
                    "VanguardOptics 來料 PPM 在 9 月持續升高；旺季前需隔離批、供應商 8D 與第二供應商資格決策。",
                    "NovaCap 的車用零件多次晚交；核准的回應是物料恢復計畫，不得在未核准情況向客戶承諾新日期。",
                    "內部來源 M-INT-03；本檔不包含 MES／ERP 明細。",
                ),
                (
                    "4. 量產設計決策",
                    "選項 A：等待供應商完全恢復，優先保護良率。選項 B：受控導入雙廠 AOI 並保留 100% 驗證。選項 C：TW-C2 與 MY-P4 分別試點，對誤報與停機設停止門檻。",
                    "決策條件包括良率、漏檢風險、夜班訓練負荷、設備產能、換線時間與資本核准。",
                    "內部來源 M-INT-04；本簡報內容不得替代資格證據或客戶核准。",
                ),
                (
                    "5. 虛構外部基準摘錄",
                    "LAB-BENCH-M01：虛構 2026 EMS 量產研究顯示，使用書面 stop/go gate 的雙供應來源專案，旺季重啟產線次數少 17%。",
                    "LAB-BENCH-M02：同一虛構研究發現，供應商恢復會議採同一版 PPM 與 OTD 定義後，狀態會議時間減少 31%。",
                    "本段只存在於此 PDF 內，專供 Researcher 練習；不是實際工程、法規或供應商績效引用。",
                ),
            ),
        ),
        "zh-cn": (
            "Q4 AI 服务器与汽车电子量产筹备简报",
            (
                (
                    "1. 执行摘要",
                    "Tailwind Traders 正为 10 月 15–21 日 Peak Shipment Week 准备 4 座 FATP 工厂。本虚构简报汇总 Q3 IQC 趋势、换线筹备与 L1-SRV 至 L5-EDG 供应商风险。",
                    "重点为 L2-NET 的 VanguardOptics 镀膜变异、L4-AUT 的 NovaCap 交期恢复，以及 10 月 12–14 日的换线、培训与备料窗口。",
                    "内部来源 M-INT-01；由 Supplier Quality、IE 与 Operations 编制。",
                ),
                (
                    "2. 跨厂筹备",
                    "TW-N1 与 TW-C2 承担大部分 AI 服务器需求；TW-S3 与 MY-P4 预计吸收汽车与边缘产品组合变化。",
                    "夜班换线需在每个工厂指定负责人、20:00 go/no-go 检查，以及区分已确认事实与假设的一页交接记录。",
                    "内部来源 M-INT-02；工程与工厂主管保留最终批准权。",
                ),
                (
                    "3. 质量与物料风险",
                    "VanguardOptics 来料 PPM 在 9 月持续升高；高峰前需隔离批次、供应商 8D 与第二供应商资质决策。",
                    "NovaCap 的汽车零件多次晚交；批准的回应是物料恢复计划，不得在未批准时向客户承诺新日期。",
                    "内部来源 M-INT-03；本文件不包含 MES/ERP 明细。",
                ),
                (
                    "4. 量产设计决策",
                    "选项 A：等待供应商完全恢复，优先保护良率。选项 B：受控导入双厂 AOI 并保留 100% 验证。选项 C：TW-C2 与 MY-P4 分别试点，对误报与停机设停止门槛。",
                    "决策条件包括良率、漏检风险、夜班培训负荷、设备产能、换线时间与资本批准。",
                    "内部来源 M-INT-04；本简报内容不得替代资质证据或客户批准。",
                ),
                (
                    "5. 虚构外部基准摘录",
                    "LAB-BENCH-M01：虚构 2026 EMS 量产研究显示，使用书面 stop/go gate 的双供应来源项目，高峰期重启产线次数少 17%。",
                    "LAB-BENCH-M02：同一虚构研究发现，供应商恢复会议采用同一版 PPM 与 OTD 定义后，状态会议时间减少 31%。",
                    "本段只存在于此 PDF 内，供 Researcher 练习；不是实际工程、法规或供应商绩效引用。",
                ),
            ),
        ),
    },
}


def _generate_pdf(track: str, language: str, output_path: Path) -> None:
    reportlab.rl_config.invariant = 1
    title, pages = RESEARCH_CONTENT[track][language]
    locale = LOCALE_DATA[language]
    styles = getSampleStyleSheet()
    body_style = ParagraphStyle(
        "LabBody",
        parent=styles["BodyText"],
        fontName=locale["pdf_font"],
        fontSize=9.5,
        leading=14,
        spaceAfter=8,
        textColor=colors.HexColor("#1F2937"),
        alignment=TA_LEFT,
    )
    heading_style = ParagraphStyle(
        "LabHeading",
        parent=styles["Heading1"],
        fontName=locale["pdf_bold_font"],
        fontSize=19,
        leading=23,
        spaceAfter=10,
        textColor=colors.HexColor(f"#{NAVY}"),
    )
    section_style = ParagraphStyle(
        "LabSection",
        parent=styles["Heading2"],
        fontName=locale["pdf_bold_font"],
        fontSize=13,
        leading=17,
        spaceAfter=8,
        textColor=colors.HexColor(f"#{BLUE}"),
    )
    source_style = ParagraphStyle(
        "LabSource",
        parent=body_style,
        fontName=locale["pdf_bold_font"],
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#4B5563"),
    )

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=title,
        author="Tailwind Traders MS-4019 Lab Generator",
        subject="Fictional prebuilt-agent training material",
    )

    story: list[Any] = [Paragraph(escape(title), heading_style)]
    for page_index, page in enumerate(pages):
        page_heading, *paragraphs = page
        if page_index > 0:
            story.append(PageBreak())
        story.append(Paragraph(escape(page_heading), section_style))
        for paragraph_index, text in enumerate(paragraphs):
            style = source_style if paragraph_index == len(paragraphs) - 1 else body_style
            story.append(Paragraph(escape(text), style))
        story.append(Spacer(1, 4 * mm))

    def draw_footer(canvas: Any, doc: Any) -> None:
        canvas.saveState()
        canvas.setFont(locale["pdf_font"], 8)
        canvas.setFillColor(colors.HexColor("#6B7280"))
        canvas.drawString(
            18 * mm,
            10 * mm,
            "Fictional MS-4019 training material — do not use as company policy or market research.",
        )
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page))
        canvas.restoreState()

    document.build(story, onFirstPage=draw_footer, onLaterPages=draw_footer)


def _validate_pdf(output_path: Path, language: str, track: str) -> None:
    reader = PdfReader(str(output_path))
    if len(reader.pages) != 5:
        raise AssertionError(f"{output_path} has {len(reader.pages)} pages, expected 5")
    expected_title, expected_pages = RESEARCH_CONTENT[track][language]
    page_texts = [
        re.sub(r"\s+", " ", page.extract_text() or "").strip()
        for page in reader.pages
    ]
    extracted = "\n".join(page_texts)
    if expected_title not in extracted:
        raise AssertionError(f"{output_path} title is missing from extracted text")
    if "LAB-BENCH" not in extracted:
        raise AssertionError(f"{output_path} is missing the fallback benchmark appendix")

    for page_index, (page_text, expected_page) in enumerate(
        zip(page_texts, expected_pages, strict=True), start=1
    ):
        expected_heading = re.sub(r"\s+", " ", expected_page[0]).strip()
        expected_first_paragraph = re.sub(r"\s+", " ", expected_page[1]).strip()
        if expected_heading not in page_text or expected_first_paragraph not in page_text:
            raise AssertionError(
                f"{output_path} page {page_index} is missing its expected body text"
            )

    pdf = pypdfium2.PdfDocument(str(output_path))
    try:
        for page_index in range(len(pdf)):
            page = pdf.get_page(page_index)
            bitmap = page.render(scale=0.4)
            image = bitmap.to_pil()
            width, height = image.size
            body_region = image.crop(
                (
                    int(width * 0.05),
                    int(height * 0.03),
                    int(width * 0.95),
                    int(height * 0.92),
                )
            ).convert("L")
            dark_pixel_count = sum(body_region.histogram()[:236])
            if dark_pixel_count < 50:
                raise AssertionError(
                    f"{output_path} page {page_index + 1} rendered blank in its body region"
                )
            image.close()
            bitmap.close()
            page.close()
    finally:
        pdf.close()


DOCX_CONTENT = {
    "retail": {
        "en": {
            "title": "Store Operations Draft Pack",
            "draft_1_heading": "Draft 1 — Store manager campaign notice",
            "draft_1": (
                "Subject: IMPORTANT EVERYONE READ THIS NOW\n\n"
                "Mega Sale starts soon. You must finish all displays by 09:00 and no coupons should be accepted "
                "unless approved. S06 and S07 had problems last time so be careful. Customers asking about "
                "pre-sale must be told something but we are still checking the exact wording. The list is on a "
                "shared file. Call Store Operations if there is a problem.\n\n"
                "This message needs a clear audience, calm tone, action checklist, escalation path and a firm "
                "reminder that Mega Sale runs 1–7 December."
            ),
            "draft_2_heading": "Draft 2 — Tailwind Rewards member preview",
            "draft_2": (
                "Mega Sale starts 1 December. Platinum members might get an early access window and pickup could "
                "be fast. Exclusions depend on the product, coupon and stock. Terms and conditions apply. We will "
                "update you soon.\n\n"
                "Rewrite this customer message in plain language. Preserve the fact that no eligibility, pickup "
                "promise or exclusion rule is final until the Campaign Manager approves it."
            ),
        },
        "zh-tw": {
            "title": "門市營運草稿包",
            "draft_1_heading": "草稿 1 — 店長活動通知",
            "draft_1": (
                "主旨：重要！所有人現在立刻看\n\n"
                "Mega Sale 快開始了。所有陳列必須在 09:00 前完成，優惠券原則上都不要收，除非有人說可以。"
                "S06、S07 上次有問題，這次一定要注意。客人問搶先購，要回答一些內容，但正確說法還在確認。"
                "清單在共享資料夾，有問題就打給 Store Operations。\n\n"
                "此訊息需要清楚受眾、冷靜語氣、行動檢核表、升級窗口，並準確保留 Mega Sale 為 12 月 1–7 日。"
            ),
            "draft_2_heading": "草稿 2 — Tailwind Rewards 會員預告",
            "draft_2": (
                "Mega Sale 將於 12 月 1 日開始。白金會員可能有搶先購，取貨也可能很快。排除品項會依商品、"
                "優惠券與庫存而不同，適用條款請另洽。我們之後會再通知。\n\n"
                "請改寫成顧客看得懂的白話文，並保留：資格、取貨承諾與排除規則在 Campaign Manager 核准前都尚未定案。"
            ),
        },
        "zh-cn": {
            "title": "门店运营草稿包",
            "draft_1_heading": "草稿 1 — 店长活动通知",
            "draft_1": (
                "主题：重要！所有人现在立刻看\n\n"
                "Mega Sale 快开始了。所有陈列必须在 09:00 前完成，优惠券原则上不要收，除非有人说可以。"
                "S06、S07 上次有问题，这次一定要注意。客户问抢先购，要回答一些内容，但准确说法还在确认。"
                "清单在共享文件夹，有问题就打给 Store Operations。\n\n"
                "此消息需要清楚受众、冷静语气、行动清单、升级路径，并准确保留 Mega Sale 为 12 月 1–7 日。"
            ),
            "draft_2_heading": "草稿 2 — Tailwind Rewards 会员预告",
            "draft_2": (
                "Mega Sale 将于 12 月 1 日开始。白金会员可能有抢先购，取货也可能很快。排除项目会依商品、"
                "优惠券与库存而不同，另附条款。我们之后会再通知。\n\n"
                "请改写成客户能理解的通俗语言，并保留：资格、取货承诺与排除规则在 Campaign Manager 批准前都尚未定案。"
            ),
        },
    },
    "mfg": {
        "en": {
            "title": "Factory Communications Draft Pack",
            "draft_1_heading": "Draft 1 — Tier-1 customer schedule update",
            "draft_1": (
                "Subject: TT-NET-800G issue / revised ETA TBD\n\n"
                "Due to the lens issue and line changes, our shipment for TT-NET-800G Optical Transceiver may move. "
                "The current internal impact is 48 hours, but this is not approved yet and TW-C2 QE is still reviewing "
                "the containment. There is no evidence of customer escape. Please do not contact other suppliers. "
                "We will provide another update when possible.\n\n"
                "Rewrite for a Tier-1 customer without concealing the 48-hour impact. Do not create a liability statement "
                "or promise a final ship date that has not been approved."
            ),
            "draft_2_heading": "Draft 2 — Cross-plant line change memo",
            "draft_2": (
                "For 12–14 October, all plants should change the lines and make sure materials are there. Night shift "
                "people need training for AOI and L2-NET. If something fails, stop and tell somebody. The go/no-go is "
                "at 20:00 but some plants said they cannot confirm because shift plans are not final. MY-P4 needs local "
                "approval and TW-C2 has the first customer lot.\n\n"
                "Rewrite as a concise checklist for supervisors. Preserve the dates 12–14 October, 20:00 gate and fact "
                "that each plant must assign a named owner."
            ),
        },
        "zh-tw": {
            "title": "工廠溝通草稿包",
            "draft_1_heading": "草稿 1 — Tier-1 客戶排程通知",
            "draft_1": (
                "主旨：TT-NET-800G 問題／新版 ETA 待定\n\n"
                "因鏡片問題與產線換線，TT-NET-800G Optical Transceiver 的出貨可能異動。目前內部評估影響 48 小時，"
                "但尚未核准，TW-C2 QE 也還在確認圍堵。沒有證據顯示客戶端已發生漏檢。請不要聯絡其他供應商，"
                "我們之後會再更新。\n\n"
                "請改寫成透明、冷靜、解方導向的 Tier-1 客戶通知，但不得隱瞞 48 小時影響，也不得自行承諾未核准的新出貨日。"
            ),
            "draft_2_heading": "草稿 2 — 跨廠換線備忘錄",
            "draft_2": (
                "10 月 12–14 日各廠都要換線並確認材料。夜班人員需接受 AOI 與 L2-NET 訓練。若有失敗就停止並通知。"
                "go/no-go 在 20:00，但部分廠區因班表未定無法確認。MY-P4 要地方核准，TW-C2 有第一批客戶產品。\n\n"
                "請改寫為領班用的精簡檢核清單；日期維持 10 月 12–14 日、門檻維持 20:00，且每廠都要有具名負責人。"
            ),
        },
        "zh-cn": {
            "title": "工厂沟通草稿包",
            "draft_1_heading": "草稿 1 — Tier-1 客户排程通知",
            "draft_1": (
                "主题：TT-NET-800G 问题/新版 ETA 待定\n\n"
                "因镜片问题与产线换线，TT-NET-800G Optical Transceiver 的出货可能调整。当前内部评估影响 48 小时，"
                "但尚未批准，TW-C2 QE 仍在确认围堵。没有证据显示客户端已发生漏检。请不要联系其他供应商，"
                "我们之后会再更新。\n\n"
                "请改写成透明、冷静、以解决方案为导向的 Tier-1 客户通知，但不得隐瞒 48 小时影响，也不得自行承诺未批准的新出货日。"
            ),
            "draft_2_heading": "草稿 2 — 跨厂换线备忘录",
            "draft_2": (
                "10 月 12–14 日各厂均需换线并确认物料。夜班人员需接受 AOI 与 L2-NET 培训。若有失败就停止并通知。"
                "go/no-go 在 20:00，但部分工厂因班次计划未定无法确认。MY-P4 需本地批准，TW-C2 有第一批客户产品。\n\n"
                "请改写为主管可用的精简检查清单；日期保持 10 月 12–14 日、门槛保持 20:00，且每厂都要有明确负责人。"
            ),
        },
    },
}


def _add_docx_run_font(paragraph: Any, font_name: str) -> None:
    for run in paragraph.runs:
        run.font.name = font_name
        run._element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", font_name)


def _generate_docx(track: str, language: str, output_path: Path) -> None:
    content = DOCX_CONTENT[track][language]
    locale = LOCALE_DATA[language]
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.78)
    section.right_margin = Inches(0.78)

    normal = document.styles["Normal"]
    normal.font.name = locale["docx_font"]
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(
        "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia",
        locale["docx_font"],
    )
    document.core_properties.author = "Tailwind Traders MS-4019 Lab Generator"
    document.core_properties.last_modified_by = "Tailwind Traders MS-4019 Lab Generator"
    document.core_properties.created = FIXED_DATETIME
    document.core_properties.modified = FIXED_DATETIME
    document.core_properties.title = content["title"]
    document.core_properties.subject = "Fictional prebuilt-agent writing exercise"
    document.core_properties.comments = "All companies, people, policies and figures are fictional."

    title = document.add_heading(content["title"], level=0)
    _add_docx_run_font(title, locale["docx_font"])
    disclaimer = document.add_paragraph(
        "Fictional MS-4019 training content. Preserve business facts and review the final draft."
    )
    disclaimer.style = document.styles["Subtitle"]
    _add_docx_run_font(disclaimer, locale["docx_font"])

    for heading_key, text_key in (
        ("draft_1_heading", "draft_1"),
        ("draft_2_heading", "draft_2"),
    ):
        heading = document.add_heading(content[heading_key], level=1)
        _add_docx_run_font(heading, locale["docx_font"])
        for block in content[text_key].split("\n\n"):
            paragraph = document.add_paragraph(block)
            _add_docx_run_font(paragraph, locale["docx_font"])
            paragraph.paragraph_format.space_after = Pt(8)
        if heading_key == "draft_1_heading":
            page_break = document.add_paragraph()
            page_break.add_run().add_break(WD_BREAK.PAGE)

    footer = section.footer.paragraphs[0]
    footer.text = "Tailwind Traders | Fictional MS-4019 Lab Asset"
    _add_docx_run_font(footer, locale["docx_font"])
    document.save(output_path)
    _canonicalize_office_file(output_path, replace_modified_timestamp=True)


def _validate_docx(output_path: Path, track: str, language: str) -> None:
    document = Document(output_path)
    content = DOCX_CONTENT[track][language]
    paragraphs = list(document.paragraphs)
    page_breaks = [
        (index, page_break)
        for index, paragraph in enumerate(paragraphs)
        for page_break in paragraph._p.iter(qn("w:br"))
        if page_break.get(qn("w:type")) == "page"
    ]
    if len(page_breaks) != 1:
        raise AssertionError(f"{output_path} must contain exactly one explicit page break")

    page_break_index, _ = page_breaks[0]
    first_page = paragraphs[:page_break_index]
    second_page = paragraphs[page_break_index + 1 :]

    def normalize(text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()

    expected_first_page = [
        content["title"],
        "Fictional MS-4019 training content. Preserve business facts and review the final draft.",
        content["draft_1_heading"],
        *content["draft_1"].split("\n\n"),
    ]
    expected_second_page = [
        content["draft_2_heading"],
        *content["draft_2"].split("\n\n"),
    ]
    actual_first_page = [normalize(paragraph.text) for paragraph in first_page]
    actual_second_page = [normalize(paragraph.text) for paragraph in second_page]
    expected_first_page = [normalize(text) for text in expected_first_page]
    expected_second_page = [normalize(text) for text in expected_second_page]

    if actual_first_page != expected_first_page:
        raise AssertionError(f"{output_path} first-page draft content or order drifted")
    if actual_second_page != expected_second_page:
        raise AssertionError(f"{output_path} second-page draft content or order drifted")


def _group_average(
    records: list[dict[str, Any]], key: str, metric: str
) -> dict[str, float]:
    groups: dict[str, list[float]] = defaultdict(list)
    for record in records:
        groups[str(record[key])].append(float(record[metric]))
    return {
        group: round(statistics.mean(values), 4)
        for group, values in sorted(groups.items())
    }


def _retail_ground_truth(records: list[dict[str, Any]]) -> dict[str, Any]:
    rating_metrics = (
        "product_rating",
        "staff_helpfulness",
        "pickup_experience",
        "overall_satisfaction",
    )
    averages = {
        metric: round(statistics.mean(record[metric] for record in records), 4)
        for metric in rating_metrics
    }
    by_channel = {
        channel: round(
            statistics.mean(
                record["overall_satisfaction"]
                for record in records
                if record["channel"] == channel
            ),
            4,
        )
        for channel in CHANNELS
    }
    wait_scores = [float(record["wait_minutes"]) for record in records]
    satisfaction = [float(record["overall_satisfaction"]) for record in records]
    click_pickup = [
        record
        for record in records
        if record["channel"] == "Click & Collect"
    ]
    return {
        "row_count": len(records),
        "rating_averages": averages,
        "lowest_rating_dimension": min(averages, key=averages.get),
        "overall_satisfaction_by_channel": by_channel,
        "lowest_satisfaction_channel": min(by_channel, key=by_channel.get),
        "wait_minutes_vs_overall_satisfaction_correlation": round(
            _pearson(wait_scores, satisfaction), 4
        ),
        "click_and_collect_average_wait_minutes": round(
            statistics.mean(record["wait_minutes"] for record in click_pickup), 4
        ),
        "click_and_collect_response_count": len(click_pickup),
        "click_and_collect_low_overall_count": sum(
            record["overall_satisfaction"] <= 3 for record in click_pickup
        ),
        "click_and_collect_average_pickup_experience": round(
            statistics.mean(record["pickup_experience"] for record in click_pickup), 4
        ),
        "overall_satisfaction_by_store": _group_average(
            records, "store", "overall_satisfaction"
        ),
        "comment_theme_counts": dict(
            sorted(Counter(record["comment_type"] for record in records).items())
        ),
    }


def _mfg_ground_truth(records: list[dict[str, Any]]) -> dict[str, Any]:
    ppm_by_supplier = _group_average(records, "supplier", "defect_ppm")
    otd_by_supplier = _group_average(records, "supplier", "otd_percent")
    delay_by_supplier = _group_average(
        records, "supplier", "lead_variance_days"
    )
    vanguard_by_month = {
        month: round(
            statistics.mean(
                record["defect_ppm"]
                for record in records
                if record["supplier"] == "VanguardOptics" and record["month"] == month
            ),
            4,
        )
        for month in ("Jul", "Aug", "Sep")
    }
    vanguard_records = [
        record for record in records if record["supplier"] == "VanguardOptics"
    ]
    return {
        "row_count": len(records),
        "average_defect_ppm_by_supplier": ppm_by_supplier,
        "highest_defect_ppm_supplier": max(ppm_by_supplier, key=ppm_by_supplier.get),
        "average_otd_percent_by_supplier": otd_by_supplier,
        "lowest_otd_supplier": min(otd_by_supplier, key=otd_by_supplier.get),
        "average_lead_variance_days_by_supplier": delay_by_supplier,
        "highest_lead_variance_supplier": max(
            delay_by_supplier, key=delay_by_supplier.get
        ),
        "vanguardoptics_ppm_by_month": vanguard_by_month,
        "vanguardoptics_total_lots_inspected": sum(
            record["lots_inspected"] for record in vanguard_records
        ),
        "vanguardoptics_total_rejected_lots": sum(
            record["rejected_lots"] for record in vanguard_records
        ),
        "lead_variance_vs_otd_correlation": round(
            _pearson(
                [float(record["lead_variance_days"]) for record in records],
                [float(record["otd_percent"]) for record in records],
            ),
            4,
        ),
        "note_theme_counts": dict(
            sorted(Counter(record["note_type"] for record in records).items())
        ),
    }


def _assert_ground_truth(
    retail: dict[str, Any], manufacturing: dict[str, Any]
) -> None:
    if len(RETAIL_COMMENT_TYPES) != 5:
        raise AssertionError("Retail comment type catalog drifted")
    if set(retail["comment_theme_counts"]) != set(RETAIL_COMMENT_TYPES):
        raise AssertionError("Retail comment theme output drifted")
    if retail["click_and_collect_response_count"] != 141:
        raise AssertionError("Click & Collect response count drifted")
    if retail["click_and_collect_low_overall_count"] != 104:
        raise AssertionError("Click & Collect low-satisfaction count drifted")
    if retail["lowest_satisfaction_channel"] != "Click & Collect":
        raise AssertionError("Click & Collect must be the lowest-satisfaction channel")
    if retail["lowest_rating_dimension"] != "pickup_experience":
        raise AssertionError("Pickup Experience must be the lowest rating dimension")
    if retail["wait_minutes_vs_overall_satisfaction_correlation"] >= -0.20:
        raise AssertionError("Retail wait/satisfaction correlation is not sufficiently negative")
    if manufacturing["highest_defect_ppm_supplier"] != "VanguardOptics":
        raise AssertionError("VanguardOptics must be the highest-PPM supplier")
    if manufacturing["lowest_otd_supplier"] != "NovaCap":
        raise AssertionError("NovaCap must be the lowest-OTD supplier")
    if manufacturing["highest_lead_variance_supplier"] != "NovaCap":
        raise AssertionError("NovaCap must have the highest lead-time variance")
    monthly_vanguard = list(
        manufacturing["vanguardoptics_ppm_by_month"].values()
    )
    if not monthly_vanguard[0] < monthly_vanguard[1] < monthly_vanguard[2]:
        raise AssertionError("VanguardOptics PPM must worsen through Q3")
    if manufacturing["lead_variance_vs_otd_correlation"] >= -0.25:
        raise AssertionError("Lead-time variance and OTD correlation must be negative")
    if manufacturing["vanguardoptics_total_lots_inspected"] != 1482:
        raise AssertionError("VanguardOptics inspected-lot total drifted")
    if manufacturing["vanguardoptics_total_rejected_lots"] != 49:
        raise AssertionError("VanguardOptics rejected-lot total drifted")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _asset_paths() -> list[Path]:
    paths: list[Path] = []
    for language in LANGUAGES:
        paths.extend(
            (
                RETAIL_ROOT
                / "session-0-analyst"
                / language
                / "Customer-Feedback-and-Loyalty-Survey.xlsx",
                RETAIL_ROOT
                / "session-0-researcher"
                / language
                / "Retail-Omnichannel-Briefing-Pack.pdf",
                RETAIL_ROOT
                / "session-0-writing-coach"
                / language
                / "Store-Ops-Draft-Pack.docx",
                MFG_ROOT
                / "session-0-analyst"
                / language
                / "Supplier-Quality-and-Line-Survey.xlsx",
                MFG_ROOT
                / "session-0-researcher"
                / language
                / "Manufacturing-Ramp-Briefing-Pack.pdf",
                MFG_ROOT
                / "session-0-writing-coach"
                / language
                / "Factory-Comms-Draft-Pack.docx",
            )
        )
    return paths


def _generate_assets() -> dict[str, Any]:
    _check_versions()
    _preflight_fonts()
    _register_fonts()

    retail_records = _build_retail_records()
    mfg_records = _build_mfg_records()
    if len(retail_records) != EXPECTED_ROWS or len(mfg_records) != EXPECTED_ROWS:
        raise AssertionError("One or more datasets do not contain exactly 360 records")

    retail_truth = _retail_ground_truth(retail_records)
    mfg_truth = _mfg_ground_truth(mfg_records)
    _assert_ground_truth(retail_truth, mfg_truth)

    numeric_by_track: dict[str, dict[str, list[tuple[Any, ...]]]] = {
        "retail": {},
        "mfg": {},
    }
    for language in LANGUAGES:
        retail_paths = [
            RETAIL_ROOT / "session-0-analyst" / language,
            RETAIL_ROOT / "session-0-researcher" / language,
            RETAIL_ROOT / "session-0-writing-coach" / language,
        ]
        mfg_paths = [
            MFG_ROOT / "session-0-analyst" / language,
            MFG_ROOT / "session-0-researcher" / language,
            MFG_ROOT / "session-0-writing-coach" / language,
        ]
        for directory in (*retail_paths, *mfg_paths):
            directory.mkdir(parents=True, exist_ok=True)

        retail_workbook = retail_paths[0] / "Customer-Feedback-and-Loyalty-Survey.xlsx"
        numeric_by_track["retail"][language] = _generate_workbook(
            retail_records, language, retail_workbook, "retail"
        )
        _validate_workbook(
            retail_workbook,
            language,
            "retail",
            numeric_by_track["retail"][language],
        )

        retail_pdf = retail_paths[1] / "Retail-Omnichannel-Briefing-Pack.pdf"
        _generate_pdf("retail", language, retail_pdf)
        _validate_pdf(retail_pdf, language, "retail")

        retail_docx = retail_paths[2] / "Store-Ops-Draft-Pack.docx"
        _generate_docx("retail", language, retail_docx)
        _validate_docx(retail_docx, "retail", language)

        mfg_workbook = mfg_paths[0] / "Supplier-Quality-and-Line-Survey.xlsx"
        numeric_by_track["mfg"][language] = _generate_workbook(
            mfg_records, language, mfg_workbook, "mfg"
        )
        _validate_workbook(
            mfg_workbook, language, "mfg", numeric_by_track["mfg"][language]
        )

        mfg_pdf = mfg_paths[1] / "Manufacturing-Ramp-Briefing-Pack.pdf"
        _generate_pdf("mfg", language, mfg_pdf)
        _validate_pdf(mfg_pdf, language, "mfg")

        mfg_docx = mfg_paths[2] / "Factory-Comms-Draft-Pack.docx"
        _generate_docx("mfg", language, mfg_docx)
        _validate_docx(mfg_docx, "mfg", language)

    for track in ("retail", "mfg"):
        canonical = numeric_by_track[track]["en"]
        for language in ("zh-tw", "zh-cn"):
            if numeric_by_track[track][language] != canonical:
                raise AssertionError(f"{track} {language} numeric parity check failed")

    paths = _asset_paths()
    if len(paths) != 18 or any(not path.exists() for path in paths):
        raise AssertionError("Expected 18 generated assets")
    return {
        "python": ".".join(map(str, EXPECTED_PYTHON)),
        "packages": EXPECTED_VERSIONS,
        "ground_truth": {
            "retail": retail_truth,
            "electronics_manufacturing": mfg_truth,
        },
        "assets": [
            {
                "path": str(path.relative_to(ROOT)),
                "bytes": path.stat().st_size,
                "sha256": _sha256(path),
            }
            for path in sorted(paths)
        ],
    }


if __name__ == "__main__":
    print(json.dumps(_generate_assets(), ensure_ascii=False, indent=2))
