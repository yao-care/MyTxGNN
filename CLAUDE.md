# TxGNN 國際化 SOP - 從初始化包建立地區藥品老藥新用預測系統

## 目標

將此初始化包轉換為您國家的藥品老藥新用預測系統。

**使用方式**：
1. 解壓縮 TxGNN_init.zip
2. 閱讀本文件，按照階段化流程執行
3. 將 `.template` 檔案改名並填入當地資訊
4. 執行預測流程

---

## 一、元件分類總覽

### 1.1 通用元件（直接使用，約 60-70%）

| 類別 | 檔案 | 說明 |
|------|------|------|
| **TxGNN 知識圖譜** | `data/node.csv`, `data/kg.csv` | 知識圖譜基礎資料（需下載） |
| **詞彙表提取** | `scripts/prepare_external_data.py` | 從 TxGNN 提取 DrugBank/疾病詞彙 |
| **藥名正規化** | `src/txgnn/mapping/normalizer.py` | 通用藥名標準化 |
| **DrugBank 映射** | `src/txgnn/mapping/drugbank_mapper.py` | 成分 → DrugBank ID |
| **KG 預測** | `src/txgnn/predict/repurposing.py` | 知識圖譜方法 |
| **DL 預測** | `src/txgnn/predict/txgnn_model.py` | 深度學習方法 |
| **通用收集器** | `collectors/clinicaltrials.py`, `pubmed.py`, `drugbank.py`, `ictrp.py` | 全球資料來源 |
| **收集器基類** | `src/txgnn/collectors/base.py` | 收集器介面 |

### 1.2 需在地化元件（約 30-40%）

| 類別 | 模板檔案 | 需修改內容 |
|------|----------|------------|
| **專案設定** | `pyproject.toml.template` | 專案名稱 |
| **欄位映射** | `config/fields.yaml.template` | 藥監局資料欄位對應 |
| **資料載入** | `src/txgnn/data/loader.py.template` | 載入邏輯 |
| **疾病映射** | `src/txgnn/mapping/disease_mapper.py.template` | DISEASE_DICT（當地語言→英文） |
| **資料處理** | `scripts/process_fda_data.py.template` | ZIP/JSON 解析 |
| **預測腳本** | `scripts/run_kg_prediction.py.template` | 微調欄位名稱 |
| **FHIR 生成** | `scripts/generate_fhir_resources.py.template` | URL 和管轄區域 |
| **新聞同義詞** | `data/news/synonyms.json.template` | 疾病/藥物同義詞 |
| **網站設定** | `docs/_config.yml.template` | 標題、URL |
| **SMART App** | `docs/smart/launch.html.template` | Client ID |
| **CI/CD** | `.github/workflows/pages.yml.template` | 部署設定 |

---

## 二、階段化實施流程

### Phase 0：專案初始化

**目標**：設定專案基礎

#### 步驟：

1. **重新命名專案**
   ```bash
   # 建議命名：{Country}TxGNN
   # 例：JpTxGNN, KrTxGNN, ThTxGNN
   mv TxGNN_init {Country}TxGNN
   cd {Country}TxGNN
   ```

2. **設定 pyproject.toml**
   ```bash
   mv pyproject.toml.template pyproject.toml
   # 編輯 pyproject.toml，修改 name 和 description
   ```

3. **下載 TxGNN 資料**
   ```bash
   mkdir -p data
   curl -L -o data/node.csv "https://dataverse.harvard.edu/api/access/datafile/7144482"
   curl -L -o data/kg.csv "https://dataverse.harvard.edu/api/access/datafile/7144484"
   ```

4. **安裝依賴**
   ```bash
   uv sync
   ```

**品質檢查點**：
- [ ] 專案已重新命名
- [ ] `pyproject.toml` 已修改
- [ ] `uv sync` 執行成功
- [ ] TxGNN 資料下載完成（node.csv ~15MB, kg.csv ~500MB）

---

### Phase 1：FDA 資料整合

**目標**：整合當地藥監局資料

#### 1.1 調查資料來源

常見藥監局資料來源：

| 國家 | 藥監局 | 資料來源 |
|------|--------|----------|
| 日本 | PMDA | https://www.pmda.go.jp/ |
| 韓國 | MFDS | https://nedrug.mfds.go.kr/ |
| 泰國 | Thai FDA | https://www.fda.moph.go.th/ |

**產出**：記錄資料來源 URL、格式、欄位說明

#### 1.2 建立欄位映射設定

```bash
mv config/fields.yaml.template config/fields.yaml
# 編輯 fields.yaml，填入欄位對應
```

**fields.yaml 範例（日本 PMDA）**：
```yaml
country_code: JP
language: ja
regulatory_agency: PMDA

field_mapping:
  license_id: "承認番号"
  brand_name_local: "販売名"
  brand_name_en: "一般名"
  ingredients: "有効成分"
  indication: "効能・効果"
  dosage_form: "剤形"
  status: "承認状況"

withdrawn_statuses:
  - "取消"
  - "回収"
```

#### 1.3 實作資料載入器

```bash
mv src/txgnn/data/loader.py.template src/txgnn/data/loader.py
# 編輯 loader.py，實作載入邏輯
```

#### 1.4 實作資料處理腳本

```bash
mv scripts/process_fda_data.py.template scripts/process_fda_data.py
# 編輯並執行
uv run python scripts/process_fda_data.py
```

**品質檢查點**：
- [ ] `config/fields.yaml` 建立完成
- [ ] `loader.py` 能正確載入資料
- [ ] `process_fda_data.py` 執行成功
- [ ] `data/raw/{country}_fda_drugs.json` 產生

---

### Phase 2：疾病映射

**目標**：建立當地語言 → 英文疾病對照

#### 2.1 建立 DISEASE_DICT

```bash
mv src/txgnn/mapping/disease_mapper.py.template src/txgnn/mapping/disease_mapper.py
# 編輯 disease_mapper.py，填入 DISEASE_DICT
```

**目標數量**：150-200 個疾病詞條

**分類建議**：

| 分類 | 建議數量 |
|------|----------|
| 心血管系統 | 15-20 |
| 呼吸系統 | 10-15 |
| 消化系統 | 15-20 |
| 神經系統 | 10-15 |
| 精神疾病 | 8-12 |
| 內分泌系統 | 10-15 |
| 肌肉骨骼 | 10-15 |
| 皮膚疾病 | 10-15 |
| 泌尿系統 | 8-12 |
| 眼科 | 5-8 |
| 耳鼻喉 | 5-8 |
| 感染症 | 10-15 |
| 過敏 | 5-8 |
| 婦科 | 8-12 |
| 腫瘤/癌症 | 10-15 |
| 一般症狀 | 15-20 |

#### 2.2 建立新聞同義詞

```bash
mv data/news/synonyms.json.template data/news/synonyms.json
# 編輯 synonyms.json，填入當地語言同義詞
```

**品質檢查點**：
- [ ] DISEASE_DICT 有 150+ 詞條
- [ ] 涵蓋所有主要疾病分類
- [ ] `synonyms.json` 建立完成

---

### Phase 3：KG 預測流程

**目標**：執行知識圖譜預測

#### 執行步驟：

```bash
# 1. 準備詞彙表
uv run python scripts/prepare_external_data.py

# 2. 設定預測腳本
mv scripts/run_kg_prediction.py.template scripts/run_kg_prediction.py
# 編輯並執行

# 3. 執行預測
uv run python scripts/run_kg_prediction.py
```

#### 預期產出：

| 檔案 | 預期內容 |
|------|----------|
| `data/external/drugbank_vocab.csv` | ~7,958 個藥物 |
| `data/external/disease_vocab.csv` | ~17,081 個疾病 |
| `data/external/drug_disease_relations.csv` | ~80,127 個關係 |
| `data/processed/repurposing_candidates.csv` | 視藥品數量而定 |

**品質檢查點**：
- [ ] 詞彙表正確產生
- [ ] `repurposing_candidates.csv` 產生
- [ ] DrugBank 映射率 > 30%
- [ ] 疾病映射率 > 20%

---

### Phase 4：網站與 FHIR

**目標**：部署文件網站與 FHIR API

#### 4.1 Jekyll 設定

```bash
mv docs/_config.yml.template docs/_config.yml
# 編輯 _config.yml，修改標題、URL、語言
```

#### 4.2 FHIR 資源設定

```bash
mv scripts/generate_fhir_resources.py.template scripts/generate_fhir_resources.py
# 編輯 BASE_URL 和 JURISDICTION
uv run python scripts/generate_fhir_resources.py
```

#### 4.3 SMART App 設定

```bash
mv docs/smart/launch.html.template docs/smart/launch.html
# 編輯 CLIENT_ID
```

#### 4.4 本地測試

```bash
cd docs
bundle install
bundle exec jekyll serve
# 訪問 http://localhost:4000
```

**品質檢查點**：
- [ ] Jekyll 本地建置成功
- [ ] `/fhir/metadata` 可存取
- [ ] FHIR 資源正確產生

---

### Phase 5：證據收集

**目標**：設定證據收集器

#### 5.1 建立當地 FDA 收集器

建立 `src/txgnn/collectors/{country}fda.py`：

```python
from .base import BaseCollector, CollectorResult

class {Country}FDACollector(BaseCollector):
    source_name = "{country}fda"

    def search(self, drug: str, disease: str | None = None) -> CollectorResult:
        # 實作搜尋邏輯
        pass
```

#### 5.2 區域臨床試驗註冊

ICTRP 涵蓋的區域註冊：
- 日本：JPRN (UMIN-CTR, JapicCTI)
- 韓國：CRIS
- 泰國：TCTR

**品質檢查點**：
- [ ] 當地 FDA 收集器建立
- [ ] ClinicalTrials.gov 收集器正常
- [ ] PubMed 收集器正常

---

### Phase 6：新聞監測

**目標**：設定健康新聞監測

#### 6.1 設定關鍵字模式

建立 `scripts/generate_news_keywords.py`，參考 TwTxGNN 版本。

#### 6.2 新增當地新聞來源

建立 `scripts/fetchers/{country}_news.py`

**品質檢查點**：
- [ ] `keywords.json` 產生
- [ ] 新聞爬蟲正常運作

---

### Phase 7：驗證與部署

**目標**：端對端驗證並部署

#### 7.1 設定 GitHub Actions

```bash
mv .github/workflows/pages.yml.template .github/workflows/pages.yml
# 編輯部署設定
```

#### 7.2 完整流程測試

```bash
uv run python scripts/process_fda_data.py
uv run python scripts/prepare_external_data.py
uv run python scripts/run_kg_prediction.py
uv run python scripts/generate_fhir_resources.py
```

#### 7.3 品質指標

| 指標 | 台灣參考值 | 目標 |
|------|-----------|------|
| FDA 藥品總數 | 71,552 | 記錄 |
| 有效藥品比例 | 33% | > 20% |
| DrugBank 映射率 | 73.87% | > 50% |
| 疾病映射率 | 44.85% | > 30% |
| 預測候選數 | 142,328 | 記錄 |

**品質檢查點**：
- [ ] 端對端流程通過
- [ ] GitHub Pages 部署成功
- [ ] SMART App 可從 SMART Launcher 啟動

---

## 三、關鍵檔案詳解

### 3.1 `config/fields.yaml`

欄位映射設定檔，定義藥監局資料欄位與標準欄位的對應關係。

### 3.2 `src/txgnn/data/loader.py`

資料載入器，根據 `fields.yaml` 載入並過濾藥品資料。

### 3.3 `src/txgnn/mapping/disease_mapper.py`

疾病映射模組，包含 `DISEASE_DICT`（當地語言→英文對照表）。

### 3.4 `scripts/process_fda_data.py`

資料處理腳本，將原始資料轉換為標準 JSON 格式。

---

## 四、GitHub Actions 設定

### 需設定的 Workflow：

| Workflow | 功能 | 需修改 |
|----------|------|--------|
| `pages.yml` | Jekyll 部署 | URL |
| `link-check.yml` | 連結檢查 | 無 |
| `check-new-evidence.yml` | 證據檢查 | 無 |

### 需設定的 Secrets：

| Secret | 用途 |
|--------|------|
| `GITHUB_TOKEN` | 自動提供 |
| `NCBI_API_KEY` | PubMed API（可選，提高速率限制） |

---

## 五、驗證清單

### 總體完成檢查

- [ ] Phase 0：專案初始化完成
- [ ] Phase 1：FDA 資料整合完成
- [ ] Phase 2：疾病映射完成
- [ ] Phase 3：KG 預測完成
- [ ] Phase 4：網站與 FHIR 完成
- [ ] Phase 5：證據收集完成
- [ ] Phase 6：新聞監測完成
- [ ] Phase 7：驗證與部署完成

### YMYL 檢查（醫療內容必檢）

- [ ] 免責聲明：「僅供研究參考，不構成醫療建議」
- [ ] 預測結果標註：「需經臨床驗證」
- [ ] 資料來源標註完整

---

## 六、附錄：區域特殊考量

### 日本 (PMDA)
- 資料格式：可能有 Shift-JIS 編碼
- 藥名：漢字/平假名/片假名混用
- 臨床試驗：JPRN (UMIN-CTR, JapicCTI, JMACCT)

### 韓國 (MFDS)
- 資料格式：UTF-8
- 藥名：韓文 + 英文音譯
- 臨床試驗：CRIS

### 泰國 (Thai FDA)
- 資料格式：UTF-8
- 藥名：泰文 + 英文
- 臨床試驗：TCTR

### 常見挑戰

1. **成分名稱變異**：同一藥物可能有不同鹽類形式
2. **品牌名映射**：當地品牌名需對應到國際名稱
3. **適應症文字解析**：不同語言的標點符號慣例不同
4. **日期格式**：各地區日期格式不同
5. **狀態碼**：有效/註銷的術語不同

---

## 常用命令

```bash
# 安裝依賴
uv sync

# 處理 FDA 資料
uv run python scripts/process_fda_data.py

# 準備詞彙表資料
uv run python scripts/prepare_external_data.py

# 執行知識圖譜預測
uv run python scripts/run_kg_prediction.py

# 生成 FHIR 資源
uv run python scripts/generate_fhir_resources.py

# 本地測試網站
cd docs && bundle exec jekyll serve

# 執行測試
uv run pytest tests/ -v
```

---

## 注意事項

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- 所有網站頁面需包含 YMYL 免責聲明

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節；
做法同 UsTxGNN，見 UsTxGNN/CLAUDE.md 同名一節）。規則與程式都在本 repo；頁面文字用馬來文，依據是NPRA 藥品註冊（data.gov.my 的 pharmaceutical_products.csv 現行註冊與撤銷清單）。本站的在地設定集中在 `src/mytxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/mytxgnn/regulatory/page_format.py`（規則在 site.py 的 HEADER_RULE） | 頁首＝Gambaran Ringkas「Tahap Bukti」（另有 Aras／Paras Bukti 寫法）格的**第一個**等級（主預測）。2026-11-12 實測 598 頁有總覽等級，全部符合；整格取最高會有 4 頁不同。front matter 沒有 parent 的頁（layout: drug 的 noindex 頁，73 頁）不掛在列表頁下，不驗 parent |
| 撤回預測 | `src/mytxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `snapshots/my_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/mytxgnn/regulatory/licenses.py` | 快照存本藥號碼與事實層；gate 依快照驗市場段落表格的號碼歸屬、狀態列與張數列、表格列狀態（本站沒有程式產生的許可證表，所以沒有程式區塊標記） |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依成分重建刪句後（`scripts/license_rebuild_run.py` 有的話會自動跑）或依 git 前後版本，把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證；本站證據包的 NPRA 紀錄沒有適應症文字，可比對 0 頁（程式照實回報） |
| gate | `scripts/check_seo_docs.py` 第 18–21 項 | 紀錄都已套用、許可證＝快照、頁首＝本站規則算出的等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、license_rebuild_run.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（排程與重建會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依成分重建後直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 181 筆紀錄（157 頁；沒有因 AI 重產而原句已不在頁面的）。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁時，會重套紀錄（有程式許可證表的站也保留舊頁的程式區塊），notes 裡的舊錯句會被紀錄再更正一次。

正文許可證張數由程式改寫（2026-11-12 用戶決定；比照 Tw 的 `page_postprocess.rewrite_count_prose`）：`scripts/rewrite_license_counts.py` 依 `snapshots/my_licenses.json.gz` 的事實層改寫正文的馬來文「N lesen sah／N pendaftaran／N produk berdaftar」張數，
規則在 `src/mytxgnn/regulatory/count_prose.py`（只改句型明確的；有保留、講證據包或查詢、相對數、劑型或廠商子集、顯示筆數、partial 頁不動；同一行有句子判斷不了就整行不動；數字已等於總數或有效數任一讀法就不動）。
程式改寫的張數不逐筆寫查核紀錄、頁面不加說明框（同 Tw）；查核紀錄 replacement／anchor 所在的句子不改。`apply_drug_reviews.py`（非 --check）結尾與 `build_license_snapshot.py` 寫完快照後都會跑，
所以每週排程、license_rebuild_run、sync_notes_to_docs 之後張數會跟著事實層更新；gate 第 22 項擋「再跑一次會變」。
判斷不了的句子（說「全部有效／全部單方」而事實不符、沒有限定詞而有效數≠總數、建立在 0 張前提上）不改，`--list` 列出，2026-11-12 已用 `--uncertain` 加進待查清單（source：正文許可證張數程式改寫判斷不了的句子），要改請寫查核紀錄。
2026-11-12 待查清單裡程式判斷不了的 20 句（18 頁）已逐句對照事實層與證據包 npra.records，以 `my-lic-20261112-*` 改寫（「全部有效」而實際有 Expired 的改成「N daripadanya sah dan 1 telah tamat tempoh」；張數照事實層；單方／複方張數照證據包成分，與事實層一致），待查清單標 resolved。trastuzumab 證據包 18 張、事實層 14 張，照事實層寫。

## 新資料查不到的登記號（2026-11-17）

2026-11-16 每週排程列出 324 張「新資料查不到」（證據包 12,462 張，超過 2% 開 issue）。用戶要求確認實際狀態：重新下載 data.gov.my
的 pharmaceutical_products.csv（現行註冊，28,387 筆）與 pharmaceutical_products_cancelled.csv（撤銷，1,623 筆；data.gov.my 只有這兩份藥品註冊資料集）逐號比對。
大小寫、空白、號碼格式都對得上（0 張是寫法差異），分三類：
- 50 張是同一張註冊換了尾碼（NPRA 登記號後的類別字母改了，或到期後以新尾碼續證；例：MAL09020971ARZ→MAL09020971ACRZ（Progynova，持有人 Bayer→Menarini）、
  MAL21046030AZ 2026-04-02 到期→MAL21046030ARZ）。判定：前 8 位數字相同、產品名與有效成分相同、現行檔裡只有一個這樣的號。
  `scripts/license_adapter.py` 的 status_index 讓舊號沿用新號的狀態：新號不在同一個證據包（12 張）→ 有效（「… (now listed as 新號)」）；
  新號已在同一個證據包（38 張）→ RETIRED_STATUS（算非有效，免得同一張註冊算兩張）。產品名或成分不同的同號不同尾碼（5 張，例：MAL11030014AZ Prevulcer／MAL11030014HA Toltravet）不認。
- 209 張兩份都沒有、證據包到期日已過（原本就是 EXPIRED_STATUS）：`confirmed_absent()` 讓排程列成「現行清單確認已不列」，不算查不到；preprocess 另記 npra_not_listed（第一次發現日，又出現就拿掉）。
- 65 張兩份都沒有、到期日未到（例：Cymbalta MAL05092473ARZ、Forxiga 5mg MAL14015013ARZ）：當時維持 2026-11-05 用戶決定的 UNKNOWN_STATUS（NPRA QUEST3+ 單筆查詢擋自動化請求）；
  2026-11-19 用戶以瀏覽器在 QUEST3+（https://quest3plus.bpfk.gov.my/pmo2/index.php）逐筆查，並對照 data.gov.my 兩份資料集 2026-11-19 03:00 版
  （txgnn/.claude/manual_license_lookup_20261117/my_npra_result_20261119.csv；QUEST3+ 只顯示號碼／品名／持有人、不顯示狀態），結果：
  - 換號 3 張（前 8 碼、持有人、成分相同，產品名不同所以自動換尾碼規則認不到；不放寬自動規則）收在 `scripts/license_adapter.py` 的人工確認表 MY_RENUMBERED（每筆附依據）：
    MAL16035030N→MAL16035030NC（MHD NutriCenta，Cameron Bioscience，到期 2031-03-26）、MAL23046028ACZ→MAL23046028AZ（Xostavid 40→Urilog 40，febuxostat，Healol，2028-04-06）、
    MAL23046029ACZ→MAL23046029AZ（Urilog 80）。處理同換尾碼：新號已在同一個證據包→RETIRED_STATUS（febuxostat、riboflavin、ascorbic_acid 等），不在（vitamin_c）→沿用新號狀態。
  - 61 張兩份資料集都沒有、QUEST3+ 依號碼與品名也查不到（例：Genvoya MAL17025022ACZ、ESBRIET 膠囊 MAL16115027ACRZ——現在只剩膠衣錠 MAL24036008／9ACRZ、Cymbalta 30／60 mg、MabThera 小瓶 2 張）
    收在人工確認表 MY_NOT_LISTED_CONFIRMED：preprocess 寫 NOT_LISTED_STATUS（「Not in current NPRA register (checked 2026-11-19 …); date of removal from the register not published」）、
    license_status＝cancelled（事實層非有效）＋npra_manual_check；confirmed_absent 回真；不依賴下載，任一份清單又查到就照清單狀態並拿掉標記。NPRA 沒有公開撤銷，頁面不寫成 dibatalkan。
    MAL20066031NC 同前 8 碼的 MAL20066031NCR 是 watsons 魚油、持有人不同，不算換號，歸這類。
  - MAL19890435ACZ TUSSIFED SYRUP：QUEST3+ 仍列、data.gov.my 兩份都不列，兩邊矛盾，維持 UNKNOWN_STATUS（每週排程「新資料查不到」1 張）。
    2026-11-21 pm 以瀏覽器在 QUEST3+ 複查：註冊號、品名 TUSSIFED、前 8 碼 MAL19890435 搜尋都只有 MAL19890435ACZ 一筆；詳細頁 Product Name／Registration No／Holder 皆 N/A，成分與包裝看起來是別的產品，沒有狀態、有效期限或撤銷字樣。仍判斷不了，維持 UNKNOWN_STATUS（結果在母目錄 .claude/manual_license_lookup_20261117/four_unknown_result_20261121.csv）。
  - 頁面（2026-11-19）：56 頁概覽狀態列／張數列照事實層同步（「status tidak dapat disahkan」拿掉）；全部非有效的頁狀態列改用母目錄 check_drug_page.py 的 SCOPE_CANCELLED["MyTxGNN"]
    「Tidak dipasarkan (tiada pendaftaran semasa: N daripada N dibatalkan, tamat tempoh atau tidak lagi tersenarai dalam daftar NPRA)」（本站 tools/txgnn 同步同一份；
    elvitegravir 1 頁新變成全部非有效，依成分對現行檔確認沒有其他 elvitegravir 產品；原本全部註銷的 andexanet_alfa、betaxolol_hydrochloride、tolbutamide、zanamivir 跟著換寫法）。
    正文與表格以 `my-lic-20261119-*`（duloxetine 2、nonivamide 1）、`my-row-20261119-*`（rituximab 2 列、tazobactam 1 列）更正，`my-lic-20261112-levodopa-1`、`my-lic-20261112-clotrimazole-1` 同 id 重發（「tanpa status」不再成立，前版存 history）。
兩份資料集任一份下載失敗或現行號碼少於 MIN_CURRENT（20,000）時不做上述判定。
- 頁面：概覽狀態列／張數列由程式同步（32 頁）；正文與表格跟新事實矛盾的以 `my-lic-20261117-*`、`my-row-20261117-*` 更正（cefoperazone、estradiol_valerate、dexmedetomidine_hydrochloride、netarsudil 2 列、thiotepa 1 列），
  apixaban、cyanocobalamin、vitamin_e 的 11-12 紀錄同 id 重發（前版存 history）。
- 同日修正換尾碼的「同一個證據包」判定：原本用全站聯集（舊號只要在任何一個也含新號的證據包就整站標 RETIRED_STATUS），同一個舊號在好幾個藥的證據包時會誤判。
  改成逐個證據包判斷（preprocess 標 `npra_duplicate_of`、update 換成 RETIRED_STATUS；其他證據包沿用新號的現行狀態）。受影響 5 個證據包 6 筆：trastuzumab（Enhertu MAL24046001ACZ，新號只在 trastuzumab_deruxtecan；14 張中 13→14 張有效，`my-lic-20261112-trastuzumab-1` 同 id 重發）、
  ofloxacin（Ducressa MAL23076003ACZ；142→143 張有效）、calcium_pantothenate、sodium_phosphate、vitamin_d（後三個沒有藥物頁）。trastuzumab 頁收 Enhertu／Kadcyla、ofloxacin 頁收 levofloxacin 產品，是原收集器依藥名子字串比對的結果；2026-11-24 第三輪用戶決定「逐站修對照並重算」後已排除（見下「第三輪」一節）。
- 同日修 `src/mytxgnn/regulatory/count_prose.py`：「1 sah dan 1 dibatalkan」的第一個數字被當成註銷數（中間跳過 sah），ambroxol 會被改成「0 sah dan 0 dibatalkan」；註銷角色的中間字不能是 sah／aktif 或數字。

## 同一 DrugBank ID 的重複公開頁改轉址（2026-11-19）

用戶 2026-11-19 決定（照 ARTxGNN 同日做法）：公開藥物頁同一 DrugBank ID（front matter drugbank_id，沒有的用證據包推斷）、預測相同的，留一頁、另一頁改轉址（layout: id_redirect、permalink 不變、sitemap: false、search_exclude、nav_exclude）。
只轉「被轉址頁的 NPRA 登記號是保留頁的子集」的組（不丟市場資料），保留頁等級不低於被轉址頁。4 頁：dextromethorphan_hbr→dextromethorphan（24⊂45 張）、
aspirin→acetylsalicylic_acid（22⊂23 張；字數平手；本站頁名照 NPRA 成分名，acetylsalicylic_acid 是 NPRA 寫法且多收 1 張）、atorvastatin_calcium→atorvastatin_calcium_trihydrate（71 張相同，保留頁有 2 筆查核紀錄）、
aminophylline_anhydrous→aminophylline_dihydrate（2 張相同、字數平手，保留等級較高的 L4 頁）。被轉址頁都沒有查核紀錄。
沒轉（登記號不是子集，要人工決定）：DB00381 amlodipine_besilate（81 張）／amlodipine_besylate（50 張，共同 3 張）、DB01075 diphenhydramine_hcl（21）／diphenhydramine_hydrochloride（34，共同 19）、DB06742 ambroxol_hcl（1）／ambroxol_hydrochloride（22，共同 0）。
公開藥物頁 646→642；被轉址頁自己的 MK 由 sync_fhir_levels 當重複刪（MK 645→641、CUD 3673→3648）；衍生檔、hreflang 照重產。
2026-11-19 同日（用戶決定「合併後轉址」）：上面沒轉的 3 組改成先合併許可證再轉址（同一個鹽的不同拼法，原收集器依頁名寫法比對 active_ingredient 才分成兩頁；DrugBank ID、預測相同）。
保留頁照當日規則（查核紀錄數→字數，差 5% 內算平手→NPRA 成分名寫法）：amlodipine_besilate（字數多 8%，也是 NPRA 多數寫法 78 vs 47）、diphenhydramine_hcl（字數多 7%；NPRA 多數寫法是 hydrochloride 34 vs 2，規則上字數先決）、ambroxol_hydrochloride（1 筆查核紀錄）。
`scripts/merge_duplicate_bundles.py`（MERGES 表）把被轉址頁證據包的紀錄（原樣，依 reg_no 去重，記 merged_from、added）併進保留頁證據包；只加不刪、可重複執行，license-refresh.yml 在排程前先跑；`scripts/rebuild_licenses_by_ingredient.py` 的 MERGE_TERMS 讓保留頁也收另一種拼法的新註冊（只列這 3 頁，不放寬一般鹽類規則）。
amlodipine_besilate 81→128 張（有效 76→123）、diphenhydramine_hcl 21→36 張（全部有效）、ambroxol_hydrochloride 22→23 張（有效 21→22）；amlodipine_besylate→amlodipine_besilate、diphenhydramine_hydrochloride→diphenhydramine_hcl、ambroxol_hcl→ambroxol_hydrochloride。
狀態列／張數列由 sync_market_rows 同步，正文張數由 count_prose 程式改寫（3 句），沒有新的查核紀錄；被轉址頁沒有查核紀錄。公開藥物頁 642→639；被轉址頁的 MK 由 sync_fhir_levels 當重複刪（MK 641→638、CUD 3648→3634）；衍生檔、hreflang 照重產。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 540 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Data terperinci mengenai mekanisme tindakan (MOA) tidak tersedia buat masa ini.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `my-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（Bahasa Melayu）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：445 頁寫入紀錄（美國仿單 394、ChEMBL 51），95 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 23 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；ChEMBL 譯文（詞組清單）後補句號 51 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 7 筆紀錄、2 頁列待查；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）6 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 97 項 → 0；找到來源 9 頁（9 筆：美國仿單 9、ChEMBL 0），仍查不到的 88 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`my-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，52 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Indikasi asal: Tidak direkodkan dalam data tempatan」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：NPRA 註冊。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：abacavir_sulfate「Indikasi asal: Tidak direkodkan dalam data tempatan」→「Di Malaysia, pendaftaran NPRA: 6 (sah: 6)」；2026-11-19 改了 444 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site MyTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 市場段落許可證表改由程式產生（2026-11-24）

用戶 2026-11-24 決定（30 站「許可證張數與狀態不再每週過期」，本站做 A；B＝正文張數程式改寫 2026-11-12 起已有，見上「正文許可證張數由程式改寫」）：
每週許可證排程只改得到概覽表狀態列／張數列，「Maklumat Pasaran Malaysia」段落裡 AI 寫的自由格式許可證表（「Nombor Kebenaran | Nama Produk | Bentuk Dos | Indikasi Diluluskan」，
劑型、適應症欄多是「Tidak direkodkan」；狀態欄寫死）每週跟 NPRA 資料過期。
- `scripts/sync_license_tables.py`：段落裡的第一張表換成程式依證據包 npra.records 產生的表
  「| No. Pendaftaran | Nama Produk (NPRA, bahasa asal) | Jenis | Pemegang Pendaftaran | Status |」（號碼、產品名、持有人照 NPRA 原文）；前後 `<!-- licenses:begin/end -->`。
  Status 照本站既有寫法、依證據包 status 換算：Sah／Sah (pendaftaran bersyarat)／Sah (kini disenaraikan sebagai MAL…)（換尾碼沿用新號）、Dibatalkan Pendaftaran（Cancelled）、
  Tamat tempoh (tiada dalam daftar semasa NPRA)（EXPIRED_STATUS）、Nombor pendaftaran lama; produk yang sama kini didaftarkan sebagai MAL…（RETIRED_STATUS）、
  Tidak lagi tersenarai dalam daftar semasa NPRA (disemak 2026-11-19)（MY_NOT_LISTED_CONFIRMED）、Status tidak dapat disahkan（UNKNOWN_STATUS）；不寫成 dibatalkan 的照實寫。
  Jenis（Bahan tunggal／Kombinasi）照 active_ingredient 的成分組數，跟 reviewer／事實層 single_total 同一規則（全站逐筆比對一致）。
  選列：換表當時報告原表依序列出的登記號（`config/license_table_pins.json`，240 頁）在前，其餘單方在前、Sah 在前、再依號碼；列數＝原表列數（最多 30；8 頁是 10-31 known_use_pages 的 30 列表），
  正文「Jadual di bawah menyenaraikan lima…」照樣成立；總數多於列數時表下一句「Jadual di atas menyenaraikan N daripada M pendaftaran NPRA bagi ubat ini.」。
  adalimumab、alpha-tocopherol_acetate、clobetasol_propionate、dexamethasone 正文說表上的都是 sah，選列裡已非有效的號拿掉。產品名含 checker 註銷字樣（例 Revoke-1.5 levonorgestrel）的有效登記排在同類最後（checker M1 會誤判）。
  段落裡原本沒有表的頁當時不加表（177 個公開頁；2026-11-24 第二輪用戶決定補表，見下節）。
  10-31 known_use_pages 表下的「Data hanya mengandungi sebahagian pendaftaran…」（證據包現在都是完整紀錄）換表時拿掉（6 頁）。
- 快照 `snapshots/my_licenses.json.gz` 另存 rows（最多 30 列）／nrows；gate 第 19 項（`site.py` program_block_problems）擋「段落有表卻不是程式區塊」「程式區塊≠快照重算」「說明句不對」。
  接上：`scripts/license_adapter.py` 的 `sync_tables`（每週排程全站重排）與 `PAGE_NOTE`；`scripts/apply_drug_reviews.py`（非 --check）結尾先重排表再跑 B；
  `scripts/build_license_snapshot.py` 寫完快照先重排表再跑 B；`scripts/sync_notes_to_docs.py` 用 `carry_block` 移植舊頁程式區塊。沒有 data/ 時依快照的列重排（`--from-snapshot`）。
- 2026-11-24 套用（資料 data-20261123-155610）：程式表 261 頁（公開 240、noindex 21）；正文張數 B 改寫 0 句（gate 第 22 項照舊通過）。
  錨在舊表列上的 6 筆查核紀錄（my-row-20261117-netarsudil-1/-2、my-row-20261119-rituximab-1/-2、tazobactam-1、my-row-20261117-thiotepa-1）標 superseded（程式表 Status 欄寫出同樣狀態）。
  用戶追加決定「查核紀錄更正文字裡的張數」：202 筆同 id 重發（前版存 history）——180 筆 note 的「Ubat ini mempunyai N pendaftaran (sah: V)」換成「Bilangan pendaftaran semasa terdapat dalam Gambaran Ringkas halaman ini.」，
  24 筆 replacement 改成不寫數字的寫法（保留哪幾張不在列、換號等事實；iron、ciprofloxacin、ketoconazole 的 claim 延到整句）。
  另寫的寬偵測（正文張數與事實層任一讀法不符、全稱 sah／tiada dibatalkan）全量掃公開頁：改前改後都是 31 句；其中 10 句是舊張數（diphenhydramine_hcl、ezetimibe、magnesium_hydroxide、omeprazole、prednisolone、
  sodium_citrate、telmisartan×2、vildagliptin、doxycycline），以 10 筆 `my-lic-20261124-*` 改成不寫數字的寫法；剩 23 句都是表上列數（跟程式表列數相同）、sekurang-kurangnya 與相對數。
  單方／複方標籤：全量掃「全部單方／N 張單方」對事實層，0 句錯（只有 2 句寬偵測誤中）。
  待查清單加 12 句：7 頁原表是空白佔位表、正文講證據包欄位空白或「isikan jadual」，換表後讀起來跟表矛盾（講證據包的句子照規則不改）。
  checker 全量前後都是 P5 1（cyclosporine，原有、無關）；gate exit 0。正文或表有變的 407 頁 last_modified_at 改 2026-11-24。
- 母目錄 `.claude/license_labels/MyTxGNN.json` 只有 Sah／Dibatalkan Pendaftaran；程式表另會寫 Tamat tempoh…、Nombor pendaftaran lama…、Tidak lagi tersenarai…、Status tidak dapat disahkan、
  Sah (pendaftaran bersyarat)／Sah (kini disenaraikan…)。lts.apply 認不得的格子不動、由 sync_tables 重排，不會列成 unsynced；要讓 lts 也認得，請在母目錄補這幾個字。

## 第二輪：缺表的頁補程式表、舊錯句寫紀錄（2026-11-24）

用戶 2026-11-24 第二輪決定（「缺表的頁補程式表」「舊錯句逐句寫查核紀錄更正」）：
- `scripts/sync_license_tables.py`：市場段落沒有表、證據包有紀錄的頁，程式區塊加在段落結尾（結尾「---」之前；段落沒有內容時＝標題下），列數 min(5, 總數)、總數較多時照樣加 SHOW 句；
  `carry_block` 同樣放在段落結尾。gate 第 19 項（site.py program_block_problems）另擋「快照有登記、市場段落卻沒有程式區塊」。補表 177 個公開頁（noindex 0 頁）。
- 跟新表矛盾的句子以 75 筆 `my-lic-20261124b-*` 與 8 筆同 id 重發（`my-lic-20261105-{arginine,calcium_lactate,citalopram,levofloxacin,levonorgestrel,miconazole,ranitidine,uracil}-1`：原本留下的「明細不可得」句一併刪，前版存 history）更正，共 78 頁：
  - 「Butiran lesen individu tidak tersedia／tidak disenaraikan…」57 句：整句刪（7 句只刪該子句，例 busulfan 保留「Teks indikasi … tidak direkodkan」、arsenic_trioxide／albutrepenonacog_alfa／dexmedetomidine 拿掉「dan tidak disenaraikan／diulang di sini」）。
  - 第一輪換掉空白佔位表的 18 頁（acalabrutinib、artesunate、atovaquone、baloxavir_marboxil、benserazide_hydrochloride、diphenoxylate_hydrochloride、linagliptin＝待查清單 12 句，另 alemtuzumab、apremilast、avanafil、azelastine_hydrochloride、bismuth_subgallate、
    brexpiprazole、bromhexine_hcl、dextrose_anhydrous、diltiazem_hydrochloride、linezolid、lixisenatide）：講「證據包欄位空白」的句子與 Nota 刪除；待辦只拿掉「號碼、品名未取得」的前提（acalabrutinib、diltiazem 留下「bentuk dos dan teks petunjuk」、atovaquone 拿掉「isikan jadual」），
    目的只有「填滿表」的待辦（artesunate、linezolid）整條刪；linezolid「Sembilan pendaftaran aktif」（實為 11）改成不寫數字。待查清單 12 句標 resolved（附 record_ids）。
  - 10-29 刪「本藥沒有登記」句留下的殘句 3 句（colchicine「Maklumat ini bercanggah…」、zonisamide「Status ini perlu disahkan semula…」、insulin_detemir「Oleh itu, jadual pendaftaran tidak dipaparkan.」）刪除；clopidogrel、pantoprazole 的殘句只是「先向 NPRA 確認」的建議，照規則保留。
  - 刪除紀錄的錨點用程式區塊結尾 `<!-- licenses:end -->`（不錨在會被 B 改寫的張數句上）；`apply_drug_reviews.display` 不顯示整行引言的「> 」。
- 查證後成立、不改：表的說明句（desogestrel 其餘 7 張是複方、lopinavir 另 2 張、mannitol 的 Dapamac 2 張、insulin_glargine 不列 Soliqua、simvastatin、fenofibrate、deferasirox、triamcinolone、olanzapine）與「Teks indikasi … tidak tersedia」（程式表沒有適應症欄）22 句；
  劑型說法（chloramphenicol「Semua produk di atas ialah titisan mata…／Tiada produk suntikan」、doxycycline、dl-camphor）對證據包全部品項成立，0 句要改。
- `site.py` 的 `_fig`（reviews_from_edits 寫紀錄說明用）改成不寫張數；既有紀錄說明裡已沒有寫死張數的（第一輪已重發）。
- 補表頁正文張數另寫寬偵測（數字＋lesen／pendaftaran／produk，含文字數詞，對事實層任一讀法）：60 個數字 0 個不符。
- checker 全量前後都是 P5 1（cyclosporine，原有）；gate exit 0。正文或表有變的 195 頁 last_modified_at 改 2026-11-24。


## 第三輪：證據包排除鹽類部分屬於另一個藥的登記、缺市場段落的頁（2026-11-24）

用戶 2026-11-24 第三輪決定（A「證據包成分對照修正」、B「整頁沒有市場段落的公開頁補程式表」）：
- A. 原收集器（collectors/npra.py）依頁名子字串比對，arginine 頁收進 COVERSYL 5MG（PERINDOPRIL ARGININE；成分是 perindopril，arginine 只是鹽類）並在程式表列成 Bahan tunggal。
  `scripts/exclude_salt_part_records.py`：SALT_PART 表（每筆附依據）列出「本藥只是另一個藥的鹽類／共晶／溶劑合物／配位基部分」的寫法；登記的成分裡含本藥名稱的都符合表上寫法、
  而且沒有任何成分本身就是本藥時，移到 `npra.excluded_records`（原紀錄照存，加 excluded_reason／excluded_basis／excluded），不刪資料。
  全站以成分主體比對掃出同類：arginine←perindopril arginine 23、potassium_chloride←glucosamine sulfate potassium chloride 17、sodium_chloride←同 13（沒有藥物頁）、
  mannitol←dapagliflozin mannitol（Dapamac）2、propylene_glycol←dasatinib propylene glycol（TAZATRED）2、polyethylene_glycol←methoxy PEG-epoetin beta（MIRCERA）6、
  potassium_acetate←7-hydroxymatairesinol potassium acetate 2、methionine←zinc methionine 19、sodium_phosphate←betamethasone／dexamethasone／prednisolone／riboflavin sodium phosphate 44（沒有藥物頁）、
  zinc←bacitracin zinc 14（沒有藥物頁），共 10 個證據包 142 筆（arginine glutamate 等本藥本身的鹽照收）。
  `rebuild_licenses_by_ingredient.py` 不補回 excluded_records；`.github/workflows/license-refresh.yml` 在 merge_duplicate_bundles 之後跑這支（重新收集證據包後也要再跑）。
  7 頁概覽列、程式表、description 由程式同步；正文矛盾 2 句以 `my-lic-20261124c-mannitol-1`（刪 Dapamac 說明）、`my-lic-20261124c-propylene_glycol-1`（「Tiga pendaftaran ditemui」改成不寫數字）更正。
  同日續做（用戶決定「逐站修對照並重算」，涵蓋子字串誤收）：同一支程式加 OTHER 表（每種寫法附依據）——登記的 active_ingredient／generic_name／product 正規化後拿掉表上「另一個藥」的寫法，
  已找不到本藥名稱（原收集器比的子字串）、表上寫法至少出現一次、沒有成分本身就是本藥 → 排除；另 RECORD_MISMATCH 收 NPRA 欄位錯植的個別登記（RESICALM MAL09102936AZ：成分 risperidone、generic_name 錯寫 budesonide）。
  全站量測公開頁（成分沒有本藥名稱 85 頁、本藥名稱只是更長名稱一部分 93 頁）的每組寫法逐一判斷：本藥的鹽／酯、拼法變體（lignocaine、frusemide、aciclovir、cefalexin、oestradiol…）、劑型或藥典字樣（micronised、pellets、BP）、
  營養來源（N-acetyl-L-tyrosine、glycyl-L-tyrosine）、多種維生素成分欄解析不全的照收；排除 41 個證據包 735 筆（都是公開頁的證據包）：glycine←Glycine max／soja（大豆）163、ofloxacin←cipro／levo／enro／marbo／danofloxacin 133、
  methionine←selenomethionine、SAM-e、hydroxymethionine、zinc monomethionine 87（另有上面 SALT_PART 的 19 筆）、camphor←Antrodia camphorata（牛樟芝）、Cinnamomum camphora（樟樹萃取）、Borneo camphor、camphor monobromide 72、desonide←budesonide 34、
  phenol←mycophenolate、propofol、植物多酚 26、benzoic_acid←PABA、2-hydroxybenzoic acid 26、citalopram←escitalopram 25、salicylic_acid←aspirin、mesalazine 24、omeprazole←esomeprazole 24、serine←phosphatidylserine、cycloserine 23、
  folic_acid←5-methyltetrahydrofolic acid 10、tretinoin←isotretinoin 8、progesterone←medroxy／hydroxyprogesterone 8、trastuzumab←deruxtecan／emtansine 7、prednisolone(_acetate)←methylprednisolone 8，其餘 1～5 筆（alanine、uracil、turoctocog_alfa、resorcinol、filgrastim、
  epinephrine、atracurium_besylate、streptomycin、ketoprofen、glycerin、ethanol、lansoprazole、aprepitant、acyclovir、valine、isoleucine、phenylalanine、vitamin_a、sodium_citrate、iron、flurbiprofen、ergometrine、daunorubicin、budesonide）。
  排除後張數變 0 的頁：0（desonide、uracil 各剩 1 張）。收集器 `collectors/npra.py` 的 `_drop_other_drugs` 照同一份表不收；每週排程同一支（license-refresh.yml）。
  正文矛盾以 `my-lic-20261124c-{desonide,ofloxacin,progesterone,methionine}-1` 更正，`my-lic-20261112-methionine-1` 同 id 重發（「sebilangan kecil produk bahan tunggal」不再成立，前版存 history）。
  noindex 頁與沒有藥物頁的證據包裡同類寫法：2026-11-24 第四輪處理（見下節）。
- B. 公開頁整頁沒有「## Maklumat Pasaran (di) Malaysia」、證據包有紀錄的 222 頁（新版報告格式）：`sync_license_tables.add_section` 在安全性段落前（213 頁；沒有就結論前 7 頁、再沒有就 Penafian 前 2 頁）補段落與程式表（列數 min(5, 總數)）；
  超過 200 頁，先回報、用戶同意（不設頁數上限）後套用；gate（licenses.py page_problems）擋「公開頁有證據包紀錄卻沒有市場段落」；license_adapter PAGE_NOTE 放行標題行。
  正文預掃與新表矛盾的句子：nitrous_oxide「data pendaftaran tempatan untuk indikasi asalnya tidak tersedia」講的是適應症文字（程式表也沒有適應症欄），查證成立、不改；其他是待辦條目，不改。正文或表有變的頁 last_modified_at 改 2026-11-24。
- `scripts/build_license_snapshot.py` 不帶 `--ws` 時不重建快照，只重排程式表、跑正文張數改寫。
- checker 全量前後都是 P5 1（cyclosporine，原有）；gate exit 0。

## 第四輪：子字串誤收排除擴到全部證據包（2026-11-24）

用戶 2026-11-24 第四輪決定：第三輪 `scripts/exclude_salt_part_records.py` 的排除（SALT_PART／OTHER／RECORD_MISMATCH）只做了公開頁的 41 個證據包，把同樣的判斷擴到 noindex 頁與沒有藥物頁的證據包（資料 data-20261124-143216）。
- 全量量測：全部 1,239 個證據包裡「沒有成分本身是本藥、而成分沒有本藥名稱／本藥名稱只是更長名稱一部分」的寫法組，非公開證據包 309 組、3,894 筆、130 個證據包（公開頁 210 組第三輪已判，這次重量不變）。
  逐組判斷：本藥的鹽／酯、拼法變體（frusemide、lignocaine、oestradiol、drosperinone）、劑型或藥典字樣（dried、heavy、micronised、2KCl／2NaCl 複鹽、for parenteral use）、營養來源（glycyl-／N-acetyl-L-tyrosine、DL-methionine）、
  同一物質的寫法（povidone-iodine 之於 iodine、各種鋅鹽之於 zinc、vitamin D2／D3 之於 vitamin D、idursulfase beta）、成分欄解析不全或 generic_name 才寫到本藥的照收；同一母藥的另一個酯（betamethasone dipropionate 頁收到 valerate，NPRA generic_name 寫 dipropionate）照收、不在這次範圍。
- 表上新增（每種寫法附依據；OTHER 表「第四輪」那段、SALT_PART 的 zinc pyrithione、sodium_phosphate 補 riboflavine 拼法、RECORD_MISMATCH 的 MENDICOF MAL20040100AZ）：
  noradrenaline（adrenaline、adrenaline_tartrate）、levobupivacaine、dexchlorpheniramine、umeclidinium、pseudoephedrine（ephedrine_hydrochloride）、methylergometrine、ethinylestradiol（estradiol）、valganciclovir、
  18F-FDG 與產品名含 glucose 的 GLUCOSENSE（gliclazide）、GLUCOsential（glucose）、esketamine、SAMe（l-methionine）、keto-leucine（leucine）、NMN 與 nicotinamide riboside（nicotinamide）、levonorgestrel（norgestrel）、esomeprazole（omeprazole_sodium）、
  醫用空氣／二氧化碳（oxygen：公司名 Sabah Oxygen、「v/v oxygen balance nitrogen」）、chlorpheniramine／dexchlorpheniramine／brompheniramine（pheniramine_maleate）、amprolium（proline）、isopropyl alcohol（propyl_alcohol）、
  水解蛋白螯合物／海洋蛋白／乳清蛋白（protein_c）、隨附溶劑「sodium chloride injection／solution」（sodium_chloride：urofollitropin、parecoxib、chorionic gonadotropin、IMOJEV 疫苗）、chlortetracycline／oxytetracycline（tetracycline_hydrochloride）、
  prothrombin（thrombin）、Echinacea purpurea／Saussurea／Fibraurea 等植物學名、hydroxyurea、carbon-14 urea（urea）、vitamin B12（vitamin_b1）、zinc pyrithione（zinc）。
  另加 KEEP 表：拿掉另一個藥的寫法後若以別的寫法仍看得到本藥就不排除（vitamin_b1 的 thiamine：B 群複方同時含 B1、B12 的照收）。
- 套用：28 個證據包排除 555 筆（urea 126、nicotinamide 91、pheniramine_maleate 75、ephedrine_hydrochloride 55、vitamin_b1 35、tetracycline_hydrochloride 34、estradiol 28、chlorpheniramine_maleate 18、norgestrel 15、propyl_alcohol 14、protein_c 10，其餘 1～7 筆），
  移到 npra.excluded_records（附 excluded_reason／excluded_basis）；證據包 local_regulatory 重算（refresh_pack_regulatory，另有 47 個前幾輪留下未重算的證據包一併更新，共 75 個）；重量後非公開組 309→237 組，剩下的都是判定照收的寫法，公開頁的組不變。
  有頁的只有 4 個 noindex 頁（estradiol 45→17、ganciclovir 5→2、nicotinamide 388→297、urea 128→2 張），概覽狀態列／張數列由 sync_market_rows 同步；這 4 頁沒有程式表、沒有正文市場句，沒有查核紀錄；adrenaline、adrenaline_tartrate 是轉址頁。
  收集器 `collectors/npra.py` 的 `_drop_other_drugs` 與每週排程（license-refresh.yml）讀同一支程式、同一份表（含 KEEP）。證據包經 data-overlay 推進 Release。
- 驗證：exclude_salt_part_records.py 第二次跑 0 筆；checker 全量前後都是 P5 1（cyclosporine，原有）；gate exit 0。

## 第五輪：同一母藥另一個酯的登記（2026-11-25）

用戶 2026-11-25 決定（第五輪第 1 條）：第四輪照收的「同一母藥的另一個酯」改成排除——betamethasone_dipropionate 證據包收到 MAL19970613AZ BETNESONE-G CREAM（NPRA active_ingredient 是 BETAMETHASONE VALERATE 0.1%，generic_name 欄錯寫 Betamethasone Dipropionate 0.05%）。
- `scripts/exclude_salt_part_records.py` 的 RECORD_MISMATCH 加 2 筆（附依據）：MAL19970613AZ（betamethasone_dipropionate）、同類的 MAL19987365AZ FOBANCORT CREAM（active_ingredient 是 BETAMETHASONE DIPROPIONATE 0.064%，generic_name 寫 Betamethasone Valerate；betamethasone_valerate 證據包）。另寫的獨立偵測（酯／鹽類名頁的證據包，紀錄成分有同一母藥的另一個酯）全量掃 1,239 個證據包，酯類不同的只有這 2 筆；其餘命中是 hcl／hydrochloride 寫法、母體 BETAMETHASONE 未寫酯（ANTASONE、BETAPRO、GERMACORT，照 active_ingredient 判斷不了，照收）。收集器 collectors/npra.py 與每週排程（license-refresh.yml）讀同一支程式，不必另接。
- 套用（Release data-20261124-230804）：2 個證據包各移出 1 筆到 npra.excluded_records；兩頁都是轉址頁（id_redirect），頁面、快照內容沒有變；證據包 local_regulatory 重算 2 個；第二次跑 0 筆。checker 前後相同（P5 1，原有）；gate exit 0。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `my-lic-20261201s-*` 137 筆、既有紀錄同 id 重發約 1 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。
- 部分收錄頁：逐頁掃過，沒有沒保留語的全稱或寫死張數的狀態句（「至少 N」這類保留句不動）。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 概覽表同義列由程式同步（2026-12-01）

用戶 2026-12-01 決定（30 站量測，有不一致的照 FRTxGNN／ThTxGNN 做法改程式同步）：報告（AI）在概覽表另寫了跟程式狀態列「Status Pasaran di Malaysia」、張數列「Bilangan Pendaftaran」同義的列，每週排程的 sync_market_rows 不認，一直停在舊值。
- `scripts/sync_known_rows.py`：「**Status NPRA**」（狀態）、「Status Pasar Malaysia」（狀態）、「Bilangan Kelulusan」（張數）、「Bilangan kelulusan」（張數）、「Bilangan Lesen」（張數）、「Bilangan Lesen Berdaftar」（張數）、「Jumlah Kelulusan」（張數）、「Jumlah Pendaftaran」（張數），照同頁程式列的值同步（狀態類照狀態列、張數類照張數列）；寫「見上列」的指向寫法、頁上沒有程式列的頁、轉址頁、查核紀錄 claim／replacement／anchor 用到的列不動。`apply_drug_reviews.py`（非 --check）結尾每次跑（sync_notes_to_docs.py、每週排程 4b 都經過）；`check_seo_docs.py` 第 23 項擋兩列不一致。
- 2026-12-01 套用：147 頁（noindex 75 頁）同步，last_modified_at 改 2026-12-01；受查核紀錄保護而沒同步的 0 列；正文沒有因此矛盾的句子，沒有新查核紀錄。bleomycin_sulfate 的「Status Pasaran Malaysia」是該頁的程式狀態列（標籤寫法不同），不在同步清單。
- 驗證：apply --check 0、gate exit 0、full_check.sh 通過。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：639 個藥中 627 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 34 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 8 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：12 頁、新紀錄 12 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 76 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 ms、在地詞放在 keywords.json 的「ms」鍵、Google News hl=ms&gl=MY&ceid=MY:ms、同義詞語言「Malay as used in Malaysia」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Malay as used in Malaysia」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：1000 個預測病名全部處理，收 458 個病名、636 個詞，不收 77 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- docs/_config.yml 原本沒有 news collection（新聞頁不會輸出），補上。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 36 則、對到 9 則；新聞頁 藥物 22、適應症 4；關鍵字 1007 個（有預測藥物 1001、有原適應症藥物 39；太寬的詞 19 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地試驗表與程式產生的在地事實表（2026-12-25）

用戶 2026-12-25 決定：沒有在地仿單全文庫的那批站（量測見母 repo `.claude/LOCAL_SOURCES_20261225.md`，本站在內）
差異化做兩樣——**在地試驗表**與**程式產生的在地事實表**。ThTxGNN 是試點站，本站照它做；
**共用程式在母 repo**（`.claude/local_trials_lib.py`、`.claude/local_facts_table_lib.py`，由 sync_site_tools.py 同步到
`tools/txgnn/.claude/`），本站只放薄殼（只有國別代碼、馬來文字樣、快照欄位、插入位置）。

### A. 在地試驗表 `## Ujian Klinikal Berdaftar di Malaysia`

- 薄殼 `scripts/build_local_trials.py`。來源：ClinicalTrials.gov API v2，
  `AREA[LocationCountry]Malaysia AND AREA[StudyType]INTERVENTIONAL AND AREA[InterventionName]"<藥>"`。
- **只收至少一個試驗機構在馬來西亞的試驗**，而且本藥確實是介入（藥名出現在標題或 interventions）。
  欄位：Nombor pendaftaran｜Tajuk ujian｜Fasa｜Status｜Bilangan peserta｜**Pusat kajian di Malaysia**｜Tempoh，
  每頁最多 12 列（依期別、收案數排序）。**試驗標題與機構名照登錄原文、不翻譯**；「本國試驗機構」是這張表的關鍵欄
  （例 Hospital Pakar Universiti Sains Malaysia、Hospital Sultanah Bahiyah、Melaka Hospital，30 站不會相同）。
- 跟既有「## Bukti Ujian Klinikal」**兩張都留**：那張是「本藥 × 本頁預測適應症」（不分國別），
  這張是「本藥在馬來西亞有沒有登記試驗」；前言寫明差別，也寫明登記不是療效證據、不改本頁等級。
- 索引 `docs/_data/local_trials_index.json`（每頁：查詢用藥名、NCT 清單、查詢日）進 git，gate 不連網也能驗；
  沒有試驗的頁不加區塊、也不列待查（「本國沒有試驗」是正常狀態）。
- 查詢藥名：front matter `monitor_inn`，沒有的 36 頁退回 title（本站這些頁的 title 全部是英文 INN，所以不需要對照表）。
- 2026-12-25 全量：公開頁 783＝**有在地試驗 342 頁（表格共 1,284 列）＋馬來西亞沒有登記試驗 441 頁**。

### B. 在地事實表 `## Ringkasan Fakta Pendaftaran NPRA di Malaysia`

- 薄殼 `scripts/build_local_facts_table.py`。**不需要新來源**：資料全部來自 `snapshots/my_licenses.json.gz` 的
  `drugs[<頁>].local`（`scripts/build_license_snapshot.py` 產生快照時依證據包 npra.records 數出來的分布），
  所以建表與 gate 都不需要 data/，每週排程重建快照就跟著更新（排程結尾會跑 `--refresh`）。
- 欄位是逐欄量測 26,791 筆紀錄後選的：`holder` Pemegang pendaftaran（864 家馬來西亞公司）、
  `description` Kategori produk NPRA（PRESCRIPTION／NON PRESCRIPTION／HEALTH SUPPLEMENT／NEW CHEMICAL ENTITY／
  BIOLOGICS／NATURAL PRODUCT／VETERINARY 共 7 類，**NPRA 專有的分類**）、`status` Jenis pendaftaran
  （PRODUCT APPROVED／CONDITIONAL REGISTRATION；156 頁有 conditional）。
  沒放：generic_name（26,791 筆有 18,909 筆是字串 "nan"）、reg_no／url（識別碼與連結）、product／active_ingredient（每筆幾乎都不同）、
  date_reg／date_end（日期不是分類）、registry（只有一個值）。
- 本站證據包的註冊號在 `reg_no`（不是 license_id），薄殼的 `prep()` 先補成 license_id 給共用程式去重用；
  同一支 prep 另把 `status` 的換號註記「(now listed as MAL…)」拿掉（那是號碼、不是註冊類型，不拿掉會把同一類散成幾十列），
  只影響本表用的副本，證據包、許可證表與事實層都不受影響。
- 「現行有效」照本站許可證表同一條規則（`scripts/sync_license_tables.py` 的 `status_class`），不是共用程式預設的 `license_status=="valid"`。
- 2026-12-25 全量：公開頁 783＝**有在地事實表 778 頁＋沒有可列的在地事實 5 頁**。

### gate（`scripts/check_seo_docs.py` 最後兩項，程式擋、不靠人讀）

試驗表：每一列都要有本國機構且 country＝Malaysia（擋退化成全球試驗表）、表＝依紀錄重算、索引說有試驗卻沒有表（或相反）、同頁兩個同名標題。
事實表：表＝依紀錄重算、紀錄的 local＝依快照重算、快照有事實卻沒有表、同頁兩個同名標題。沒有快照／索引時只比頁面與紀錄。

資料更新後：`python3 scripts/build_local_trials.py`（重查 CTG；`--resume` 可中斷續跑、`--check-online` 只複查索引）、
`python3 scripts/build_local_facts_table.py --refresh`，最後都要跑 `python3 scripts/apply_drug_reviews.py`。
