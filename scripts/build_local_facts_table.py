#!/usr/bin/env python3
"""藥物頁「## Ringkasan Fakta Pendaftaran NPRA di Malaysia」（程式產生的在地事實表）的薄殼（MyTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/my_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 npra.records 數出來的分布）。

本站證據包的欄位跟別站不同（NPRA 的欄名）：註冊號在 `reg_no`（不是 license_id），所以快照那一步要先用
`prep()` 把 reg_no 複製成共用程式去重用的 license_id；本檔的 prep 是唯一做這件事的地方。

本站放哪些欄（2026-12-25 逐欄量測證據包 26,791 筆紀錄的「非空筆數／相異值數／每頁相異值中位數」，只放兩者都夠大的）：
  holder        Pemegang pendaftaran（864 家馬來西亞公司名，每頁中位數 3）
  description   Kategori produk NPRA（PRESCRIPTION／NON PRESCRIPTION／HEALTH SUPPLEMENT／NEW CHEMICAL ENTITY／
                BIOLOGICS／NATURAL PRODUCT／VETERINARY 共 7 類）＝**NPRA 專有的產品分類，別站沒有**
  status        Jenis pendaftaran（只數現行有效，所以是 PRODUCT APPROVED／CONDITIONAL REGISTRATION 等 NPRA 原文）
沒有放的欄：generic_name（26,791 筆有 18,909 筆是字串 "nan"，不是資料）、reg_no／url（識別碼與連結）、product／active_ingredient（每筆幾乎都不同，沒有分布可言）、
  date_reg／date_end（日期，不是分類）、registry（整批只有「NPRA Malaysia」一個值）。

「現行有效」的判定沿用本站 scripts/sync_license_tables.py 的 status_class()（跟事實層同一條規則），
不是共用程式預設的 license_status=="valid"——本站證據包只有 124／26,791 筆有 license_status。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("my_slt", ROOT / "scripts" / "sync_license_tables.py")
_SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_SLT)


def is_valid(r):
    """現行有效＝本站許可證表同一條規則（scripts/sync_license_tables.py status_class）"""
    return _SLT.status_class(r) == "valid"


JUNK = {"nan", "none", "null", "n/a", "na", "-", "--"}


def prep(records):
    """(1) NPRA 的註冊號欄是 reg_no；共用程式以 license_id 去重，所以先補上。
    (2) 證據包裡 pandas 轉出來的佔位字串（"nan" 等）當成空值，不要變成表上的一列
        （2026-12-25 量測：generic_name 有 18,909／26,791 筆是字串 "nan"，所以本站也沒有把 generic_name 放進表）。
    都不改原紀錄。"""
    out = []
    for r in records or []:
        d = dict(r)
        if not d.get("license_id") and d.get("reg_no"):
            d["license_id"] = d["reg_no"]
        for k, v in list(d.items()):
            if isinstance(v, str) and v.strip().lower() in JUNK:
                d[k] = ""
        # (3) 換號的註冊，status 寫成「PRODUCT APPROVED (now listed as MAL…)」（adapter 2026-11-17 加的註記）：
        #     本表的「Jenis pendaftaran」要的是 NPRA 的註冊類型，括號裡的新號碼不是分類，會讓同一類散成幾十列。
        #     只在本表用的副本上拿掉這段註記，證據包、許可證表與事實層都不受影響。
        if isinstance(d.get("status"), str):
            d["status"] = re.sub(r"\s*\(now listed as [^)]+\)", "", d["status"]).strip()
        out.append(d)
    return out


HEADING = "## Ringkasan Fakta Pendaftaran NPRA di Malaysia"
BEFORE = [r"^## Pertimbangan Keselamatan\b", r"^## Kesimpulan dan Langkah Seterusnya\b",
          r"^## Penafian\b"]
FIELDS = [("holder", "Pemegang pendaftaran", 6),
          ("description", "Kategori produk NPRA", 7),
          ("status", "Jenis pendaftaran", 3)]

TEXT = {
    "country": "Malaysia",
    "cols": ["Kategori", "Nilai (teks asal NPRA)", "Pendaftaran yang sah"],
    "lead": ("Jadual ini dijana oleh program daripada data pendaftaran NPRA yang digunakan dalam laporan ini. "
             "Bagi {drug}, data mengandungi {total} pendaftaran: {valid} masih sah dan {cancelled} telah "
             "dibatalkan atau tidak lagi tersenarai. Angka dalam jadual hanya mengira pendaftaran yang masih sah, "
             "dan nilai dalam lajur «Nilai» disalin daripada teks asal NPRA tanpa diterjemahkan."),
    "other": "{n} nilai lain",
    "names": {},
    "tail": ("Sumber: pendaftaran produk NPRA mengikut data yang digunakan dalam laporan ini; dikira daripada "
             "{valid} pendaftaran yang masih sah di {country}. Program mengira semula jadual ini setiap kali data "
             "pendaftaran berubah. Disemak pada {accessed}"),
    "summary": "Ringkasan fakta pendaftaran NPRA di {country} (dikira daripada {valid} pendaftaran yang sah)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（持證商、NPRA 產品分類、註冊類型的分布，只數現行有效的註冊），"
                "不需要新來源。模型預測、證據等級與其他正文不動。"),
    "note": ("Angka dalam jadual dikira daripada data pendaftaran NPRA yang digunakan dalam laporan ini dan "
             "program mengira semula setiap kali data berubah."),
    "source": {"title": "NPRA — Pendaftaran produk (QUEST3+)",
               "url": "https://npra.gov.my/index.php/en/"},
}

CFG = L.Cfg(ROOT, "my", HEADING, BEFORE, TEXT, FIELDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
