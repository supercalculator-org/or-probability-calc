[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0.33→1.58、383%の落差：OR確率計算機の4条件で1.0の上限を越えた入力

[![Domain](https://img.shields.io/badge/domain-Statistics-%26-Probability-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-ST-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**同じ式に4組の再現可能なパラメータ。独立事象は安全圏に留まり、依存事象の境界入力が prob_or を1.576まで押し上げた。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Statistics & Probability / 统计与概率 (`ST`) |
| サブカテゴリ | Regression & Correlation / 回归与相关 (`ST-05`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-04032` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 4条件で prob_or は 0.32592 から 1.576（+383.55%）へ上昇。最初の3件は safe のまま、4件目だけ warning。P(A)=0.98、P(B)=0.836 に対し P(A∩B)=0.24 は矛盾し、出力が確率上限 1.0 を越えています。

### 本レポートで回答するよくある質問

- **OR確率計算機は何を計算しますか？**
- **4件目が1.576になるのはなぜですか？確率は1を超えませんか？**
- **critical とラベルされた3件目が safe なのはなぜですか？**
- **結果を再現したり方法比較を行ったりするには？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
| --- | --- | --- | ---: | --- | --- |
| `or-probability--st-1183` | `prob_a` | number | 0.6 | empty | empty |
| `or-probability--st-1183` | `prob_b` | number | 0.4 | empty | empty |
| `or-probability--st-1183` | `events_type` | select | independent | - | - |
| `or-probability--st-1183` | `prob_intersection` | number | 0.24 | empty | empty |
| `e4-device_compliance-08-041--st-1890` | `n` | number | 40 | empty | empty |
| `e4-device_compliance-08-041--st-1890` | `mean_x` | number | 100 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `sd_x` | number | 15 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `mean_y` | number | 102 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `sd_y` | number | 15.5 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `r` | number | 0.98 | empty | empty |
| `e4-device_compliance-08-041--st-1890` | `bias` | number | 2 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `sd_diff` | number | 3 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `tea_percent` | number | 10 | % | % |
| `e4-device_compliance-08-041--st-1890` | `max_abs_diff` | number | 6 | mg/dL | mg/dL, mmol/L, g/L |
| `e4-device_compliance-08-041--st-1890` | `outlier_multiplier` | number | 4 | empty | empty |

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
| --- | --- | --- | ---: | :---: |
| `or-probability--st-1183` | `prob_or` | dimensionless | 4 | ✓ |
| `or-probability--st-1183` | `prob_neither` | dimensionless | 4 |  |
| `or-probability--st-1183` | `prob_exactly_one` | dimensionless | 4 |  |
| `or-probability--st-1183` | `prob_intersection_calc` | dimensionless | 4 |  |
| `e4-device_compliance-08-041--st-1890` | `slope_b` | 1 | 4 |  |
| `e4-device_compliance-08-041--st-1890` | `intercept_a` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `bias_mean_diff` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `loa_upper` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `loa_lower` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `loa_width` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `tea_abs` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `loa_margin_ratio` | 1 | 4 | ✓ |
| `e4-device_compliance-08-041--st-1890` | `mean_abs_diff` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `outlier_threshold` | mg/dL | 3 |  |
| `e4-device_compliance-08-041--st-1890` | `max_abs_diff_ratio` | 1 | 4 |  |
| `e4-device_compliance-08-041--st-1890` | `proportional_error_pct` | % | 3 |  |

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `or-probability--st-1183` | — |
| `e4-device_compliance-08-041--st-1890` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[回帰と相関 · OR確率計算機](https://www.supercalculator.top/ja/calc/or-probability--st-1183)** — `ST-1183` / `or-probability--st-1183`
  - 入力パラメータ: prob_a (empty), prob_b (empty), events_type (-), prob_intersection (empty)
  - 出力結果: prob_or (dimensionless), prob_neither (dimensionless), prob_exactly_one (dimensionless), prob_intersection_calc (dimensionless)
  - 準拠規格: `REF-ST-05` · ソース: `src/or-probability--st-1183.js`, `src/or-probability--st-1183.py`
- **[CLSI EP09 検査方法比較と許容総誤差計算機](https://www.supercalculator.top/ja/calc/e4-device_compliance-08-041--st-1890)** — `ST-1890` / `e4-device_compliance-08-041--st-1890`
  - 入力パラメータ: n (empty), mean_x (mg/dL), sd_x (mg/dL), mean_y (mg/dL), sd_y (mg/dL), r (empty), bias (mg/dL), sd_diff (mg/dL), tea_percent (%), max_abs_diff (mg/dL), outlier_multiplier (empty)
  - 出力結果: slope_b (1), intercept_a (mg/dL), bias_mean_diff (mg/dL), loa_upper (mg/dL), loa_lower (mg/dL), loa_width (mg/dL), tea_abs (mg/dL), loa_margin_ratio (1), mean_abs_diff (mg/dL), outlier_threshold (mg/dL), max_abs_diff_ratio (1), proportional_error_pct (%)
  - 準拠規格: `EXT4-CLSI-EP09` · ソース: `src/e4-device_compliance-08-041--st-1890.js`, `src/e4-device_compliance-08-041--st-1890.py`

## リポジトリ構成

```text
0-33-to-1-58-the-383-gap-inside-one-or-probability-calculator-and-input-that/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/ja/insights/st-05-or-probability-threshold-comparison-04032)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/or-probability--st-1183.js"); console.log(calculate({"prob_a":0.6,"prob_b":0.4,"events_type":"independent","prob_intersection":0.24}, {"prob_a":"empty","prob_b":"empty","prob_intersection":"empty"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/or-probability--st-1183.py'); print(m['calculate']({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
