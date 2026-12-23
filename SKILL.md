---
name: 0-33-to-1-58-the-383-gap-inside-one-or-probability-calculator-and-input-that
description: 'Data comparison report: 0.33 to 1.58: the 383% gap inside one OR Probability Calculator — and the input that breaks the 1.0 ceiling. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0.33 to 1.58: the 383% gap inside one OR Probability Calculator — and the input that breaks the 1.0 ceiling'
  - 'OR probability calculator'
  - 'union probability'
  - 'threshold analysis'
  - 'independent events'
  - 'dependent events'
  - 'or-probability--st-1183'
  - 'e4-device_compliance-08-041--st-1890'
---

# 0.33 to 1.58: the 383% gap inside one OR Probability Calculator — and the input that breaks the 1.0 ceiling

[![Domain](https://img.shields.io/badge/domain-Statistics-%26-Probability-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-ST-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Four reproducible parameter sets keep the first three runs safe, then a dependent case pushes prob_or to 1.576 — a warning, not a usable probability.

Domain: **Statistics & Probability / 统计与概率** (`ST`), sub-category `ST-05` (Regression & Correlation). Article `TRD-04032`, key `st-05-or-probability-threshold-comparison-04032`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `ST-1183` — OR Probability Calculator

- Slug: `or-probability--st-1183` · Site: https://www.supercalculator.top/calc/or-probability--st-1183 · Standard: `REF-ST-05`
- Source: `src/or-probability--st-1183.js` / `src/or-probability--st-1183.py`
- Inputs:
  - `prob_a` (number, default `0.6`, unit `empty`, allowed: empty)
  - `prob_b` (number, default `0.4`, unit `empty`, allowed: empty)
  - `events_type` (select, default `independent`, unit `-`, allowed: -)
  - `prob_intersection` (number, default `0.24`, unit `empty`, allowed: empty)
- Outputs:
  - `prob_or` (unit `dimensionless`, precision 4, PRIMARY)
  - `prob_neither` (unit `dimensionless`, precision 4)
  - `prob_exactly_one` (unit `dimensionless`, precision 4)
  - `prob_intersection_calc` (unit `dimensionless`, precision 4)

### `ST-1890` — CLSI EP09 Method Comparison & Total Allowable Error Calculator

- Slug: `e4-device_compliance-08-041--st-1890` · Site: https://www.supercalculator.top/calc/e4-device_compliance-08-041--st-1890 · Standard: `EXT4-CLSI-EP09`
- Source: `src/e4-device_compliance-08-041--st-1890.js` / `src/e4-device_compliance-08-041--st-1890.py`
- Inputs:
  - `n` (number, default `40`, unit `empty`, allowed: empty)
  - `mean_x` (number, default `100`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `sd_x` (number, default `15`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `mean_y` (number, default `102`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `sd_y` (number, default `15.5`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `r` (number, default `0.98`, unit `empty`, allowed: empty)
  - `bias` (number, default `2`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `sd_diff` (number, default `3`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `tea_percent` (number, default `10`, unit `%`, allowed: %)
  - `max_abs_diff` (number, default `6`, unit `mg/dL`, allowed: mg/dL / mmol/L / g/L)
  - `outlier_multiplier` (number, default `4`, unit `empty`, allowed: empty)
- Outputs:
  - `slope_b` (unit `1`, precision 4)
  - `intercept_a` (unit `mg/dL`, precision 3)
  - `bias_mean_diff` (unit `mg/dL`, precision 3)
  - `loa_upper` (unit `mg/dL`, precision 3)
  - `loa_lower` (unit `mg/dL`, precision 3)
  - `loa_width` (unit `mg/dL`, precision 3)
  - `tea_abs` (unit `mg/dL`, precision 3)
  - `loa_margin_ratio` (unit `1`, precision 4, PRIMARY)
  - `mean_abs_diff` (unit `mg/dL`, precision 3)
  - `outlier_threshold` (unit `mg/dL`, precision 3)
  - `max_abs_diff_ratio` (unit `1`, precision 4)
  - `proportional_error_pct` (unit `%`, precision 3)

## When to use

- Answering quantitative questions in Statistics & Probability / Regression & Correlation, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/or-probability--st-1183.js"); console.log(calculate({"prob_a":0.6,"prob_b":0.4,"events_type":"independent","prob_intersection":0.24}, {"prob_a":"empty","prob_b":"empty","prob_intersection":"empty"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/or-probability--st-1183.py'); print(m['calculate']({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/st-05-or-probability-threshold-comparison-04032
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
