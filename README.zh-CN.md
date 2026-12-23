[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.33 到 1.58 的 383% 反差：OR 概率计算器 4 组阈值实测，最后一点竟越界

[![Domain](https://img.shields.io/badge/domain-Statistics-%26-Probability-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-ST-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**同一公式、4 组可复现参数：独立事件一路安全，依赖事件在临界输入下把 OR 概率推到 1.576，超过概率上界。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Statistics & Probability / 统计与概率 (`ST`) |
| 二级子类 | Regression & Correlation / 回归与相关 (`ST-05`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-04032` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 4 组参数让 prob_or 从 0.32592 升到 1.576（+383.55%）。前三组保持 safe，第四组触发 warning：当 P(A∩B)=0.24 与 P(A)=0.98、P(B)=0.836 不相容时，输出越过 1.0，这不是可解释概率，而是输入一致性报警。

### 完整报告中的高频问题

- **OR 概率计算器到底算什么？**
- **为什么第四组会出现 1.576，概率能超过 1 吗？**
- **为什么标成 critical 超限区的第三组仍是 safe？**
- **如何复现这些结果或做方法学比对？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `or-probability--st-1183` | — |
| `e4-device_compliance-08-041--st-1890` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[回归与相关 · OR 概率 计算器](https://www.supercalculator.top/zh-cn/calc/or-probability--st-1183)** — `ST-1183` / `or-probability--st-1183`
  - 输入参数: prob_a (empty), prob_b (empty), events_type (-), prob_intersection (empty)
  - 输出结果: prob_or (dimensionless), prob_neither (dimensionless), prob_exactly_one (dimensionless), prob_intersection_calc (dimensionless)
  - 标准依据: `REF-ST-05` · 源码: `src/or-probability--st-1183.js`, `src/or-probability--st-1183.py`
- **[CLSI EP09 检验方法学比对与允许总误差计算器](https://www.supercalculator.top/zh-cn/calc/e4-device_compliance-08-041--st-1890)** — `ST-1890` / `e4-device_compliance-08-041--st-1890`
  - 输入参数: n (empty), mean_x (mg/dL), sd_x (mg/dL), mean_y (mg/dL), sd_y (mg/dL), r (empty), bias (mg/dL), sd_diff (mg/dL), tea_percent (%), max_abs_diff (mg/dL), outlier_multiplier (empty)
  - 输出结果: slope_b (1), intercept_a (mg/dL), bias_mean_diff (mg/dL), loa_upper (mg/dL), loa_lower (mg/dL), loa_width (mg/dL), tea_abs (mg/dL), loa_margin_ratio (1), mean_abs_diff (mg/dL), outlier_threshold (mg/dL), max_abs_diff_ratio (1), proportional_error_pct (%)
  - 标准依据: `EXT4-CLSI-EP09` · 源码: `src/e4-device_compliance-08-041--st-1890.js`, `src/e4-device_compliance-08-041--st-1890.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/zh-cn/insights/st-05-or-probability-threshold-comparison-04032)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/or-probability--st-1183.js"); console.log(calculate({"prob_a":0.6,"prob_b":0.4,"events_type":"independent","prob_intersection":0.24}, {"prob_a":"empty","prob_b":"empty","prob_intersection":"empty"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/or-probability--st-1183.py'); print(m['calculate']({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
