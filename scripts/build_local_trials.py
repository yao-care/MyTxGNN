#!/usr/bin/env python3
"""藥物頁「## Ujian Klinikal Berdaftar di Malaysia」（在地試驗表）的薄殼（MyTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「Bukti Ujian Klinikal／Bukti Percubaan Klinikal」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、馬來文字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯**。
沒有 front matter monitor_inn 的頁（2026-12-25 量測 36 頁）照共用程式的規則退回 front matter title，
本站這些頁的 title 全部是英文 INN（例「Acetaminophen」「Calcium Carbonate」），直接當 CTG 的 InterventionName 用，所以不需要對照表。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run       # 只查、只印數字
  python3 scripts/build_local_trials.py --check         # gate 用（不連網）
  python3 scripts/build_local_trials.py --check-online  # 重查 CTG，確認索引（含「沒有試驗」的頁）仍然成立
  python3 scripts/build_local_trials.py --refresh       # 不連網，依既有紀錄重算表格文字（改字樣後用）
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Malaysia"          # CTG AREA[LocationCountry] 的值
HEADING = "## Ujian Klinikal Berdaftar di Malaysia"
BEFORE = [r"^## Maklumat Pasaran di Malaysia\b", r"^## Maklumat Pasaran Malaysia\b",
          r"^## Pertimbangan Keselamatan\b", r"^## Kesimpulan dan Langkah Seterusnya\b",
          r"^## Penafian\b"]

TEXT = {
    "country": "Malaysia",
    "cols": ["Nombor pendaftaran", "Tajuk ujian", "Fasa", "Status", "Bilangan peserta",
             "Pusat kajian di Malaysia", "Tempoh"],
    "lead": ("Jadual ini menyenaraikan ujian klinikal jenis intervensi yang didaftarkan dalam ClinicalTrials.gov "
             "yang menyebut {drug} sebagai intervensi dan mempunyai sekurang-kurangnya satu pusat kajian di {country}. "
             "Jadual ini berbeza daripada bahagian «Bukti Ujian Klinikal» pada halaman ini, yang membincangkan ujian "
             "bagi indikasi yang diramalkan oleh model tanpa tapisan negara; jadual ini menjawab soalan lain, iaitu "
             "sama ada ubat ini mempunyai ujian berdaftar di {country}. "
             "Tajuk ujian dan nama pusat kajian disalin daripada rekod pendaftaran dan tidak diterjemahkan. "
             "Pendaftaran ujian bukan bukti bahawa ubat ini berkesan bagi indikasi tersebut, dan ia tidak mengubah "
             "tahap bukti atau cadangan pada halaman ini."),
    "fac_sep": " · ",   # 分隔符實測見本次量測紀錄（CTG 的 facility 名稱本身含「;」與「 / 」）
    "fac_more": " dan {n} pusat lagi",
    "tail": ("Sumber: ClinicalTrials.gov (tapisan AREA[LocationCountry]Malaysia AND AREA[StudyType]INTERVENTIONAL). "
             "{total} rekod ditemui; {shown} dipaparkan, disusun mengikut fasa dan bilangan peserta. "
             "Disemak pada {accessed}"),
    "summary": "Ujian berdaftar di {country}: {n} (dipilih daripada ClinicalTrials.gov mengikut negara pusat kajian)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在馬來西亞的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("Jadual ini hanya memaparkan data pendaftaran. Pendaftaran bukan bukti keberkesanan dan tiada tahap "
             "bukti pada halaman ini yang diubah."),
}

CFG = L.Cfg(ROOT, "my", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
