#!/usr/bin/env python3
"""搜尋索引（docs/data/search-index.json）的 drugs[].original 照藥物頁的原適應症同步。

2026-12-01（用戶決定「全部改讀頁面」，照 TwTxGNN 第七輪、JpTxGNN 51bc129）：索引的 original 以前取自證據包
（知識圖譜的英文已知適應症、或收錯品項的適應症），跟頁面對不上；SMART App 與站內搜尋顯示的是索引的值。
規則：頁面快速總覽「原適應症」列（標籤照母目錄 drug_meta_description.py 的 ORIG_LABEL；值原文照抄）；
沒有這列就用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。
照母目錄 rebuild_search_index.py 截 50 字；母目錄重產索引時會沿用既有 original，同步一次後不會被改回。
用法：python3 scripts/sync_search_index_originals.py [--check]
apply_drug_reviews.py（非 --check）結尾自動跑；check_seo_docs.py 擋不一致。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "docs" / "data" / "search-index.json"
DRUGS = ROOT / "docs" / "_drugs"
MAXLEN = 50
ORIG_LABEL = re.compile(r"Original|Alkuperäinen indikaatio|原適應症|既存適応症|Ursprüngliche|origen|d.origine|originale|Alkuperäinen|Opprinnelig|Ursprunglig|Oprindelig|Oorspronkelijke|الأصلي|기존 적응증|asal|เดิม", re.I)
DESC = re.compile(r'^description:\s*"(.*)"\s*$', re.M)


def _plain(s):
    s = re.sub(r"\(?\[[^\]]*PDF[^\]]*\]\([^)]*\)\)?", "", s)  # 只有連結的「仿單 PDF」不是適應症文字
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"^[\s;；,、]+|[\s;；,、]+$", "", re.sub(r"(\s*[;；]\s*)+", "; ", s))
    s = s.replace("**", "").replace("<br>", " ").replace("<br/>", " ")
    return re.sub(r"\s+", " ", s).strip()


def _body(t):
    return t.split("\n---", 2)[-1] if t.startswith("---") else t


def page_original(slug):
    f = next((DRUGS / f"{c}.md" for c in (slug, slug.replace("-", "_")) if (DRUGS / f"{c}.md").exists()), None)
    if f is None:
        return None
    t = f.read_text(encoding="utf-8")
    for a, b in re.findall(r"^\|([^|\n]+)\|([^|\n]+)\|", _body(t), re.M):
        if ORIG_LABEL.search(a) and not re.search(r"[_`]", a) and not re.search(r"---", b):
            return _plain(b)[:MAXLEN]
    d = DESC.search(t)
    if d:
        m = re.search(r"(?:%s)[^:：]{0,25}[:：]\s*(.*)$" % ORIG_LABEL.pattern, d.group(1), re.I)
        if m:
            return _plain(m.group(1))[:MAXLEN]
    return ""


def _load():
    raw = INDEX.read_text(encoding="utf-8")
    return raw, json.loads(raw)


def problems():
    if not INDEX.exists():
        return []
    _, d = _load()
    out = []
    for x in d.get("drugs", []):
        p = page_original(x.get("slug", ""))
        if p is not None and (x.get("original") or "") != p:
            out.append(f"{x.get('slug')}：索引「{(x.get('original') or '')[:20]}」≠頁面「{p[:20]}」")
    return out


def run():
    if not INDEX.exists():
        return 0
    raw, d = _load()
    n = 0
    for x in d.get("drugs", []):
        p = page_original(x.get("slug", ""))
        if p is not None and (x.get("original") or "") != p:
            x["original"] = p
            n += 1
    if n:
        compact = ", " not in raw[:300] and ": " not in raw[:300]
        out = json.dumps(d, ensure_ascii=False, separators=(",", ":") if compact else None)
        INDEX.write_text(out + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    return n


if __name__ == "__main__":
    if "--check" in sys.argv:
        p = problems()
        for e in p[:20]:
            print("  ✗", e)
        print(f"搜尋索引原適應症：{'✗' if p else '✓'} 跟頁面不一致 {len(p)} 個")
        sys.exit(1 if p else 0)
    print(f"搜尋索引原適應症：已同步 {run()} 個")
