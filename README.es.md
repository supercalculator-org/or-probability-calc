[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0,33 a 1,58: una brecha del 383 % en la calculadora de probabilidad OR y la entrada que rompe el techo de 1,0

[![Domain](https://img.shields.io/badge/domain-Statistics-%26-Probability-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-ST-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Cuatro juegos de parámetros reproducibles mantienen los tres primeros casos en zona segura; un caso dependiente empuja prob_or a 1,576, una advertencia y no una probabilidad utilizable.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Statistics & Probability / 统计与概率 (`ST`) |
| Subcategoría | Regression & Correlation / 回归与相关 (`ST-05`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-04032` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La misma fórmula OR produjo 0,32592 → 1,576 dimensionless (+383,55 %). La señal real no es la etiqueta sino el techo: P(A∩B)=0,24 es incompatible con P(A)=0,98 y P(B)=0,836, así que la salida supera 1 y activa warning.

### Preguntas respondidas en el informe completo

- **¿Qué calcula la calculadora de probabilidad OR?**
- **¿Por qué el cuarto caso da 1,576? ¿Una probabilidad puede superar 1?**
- **¿Por qué el caso critical sigue en safe?**
- **¿Cómo reproduzco estos resultados o hago una comparación de métodos?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `or-probability--st-1183` | — |
| `e4-device_compliance-08-041--st-1890` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Calculadora de Probabilidad OR](https://www.supercalculator.top/es/calc/or-probability--st-1183)** — `ST-1183` / `or-probability--st-1183`
  - Entradas: prob_a (empty), prob_b (empty), events_type (-), prob_intersection (empty)
  - Salidas: prob_or (dimensionless), prob_neither (dimensionless), prob_exactly_one (dimensionless), prob_intersection_calc (dimensionless)
  - Referencia normativa: `REF-ST-05` · Código fuente: `src/or-probability--st-1183.js`, `src/or-probability--st-1183.py`
- **[Calculadora CLSI EP09 de comparación de métodos y error total admisible](https://www.supercalculator.top/es/calc/e4-device_compliance-08-041--st-1890)** — `ST-1890` / `e4-device_compliance-08-041--st-1890`
  - Entradas: n (empty), mean_x (mg/dL), sd_x (mg/dL), mean_y (mg/dL), sd_y (mg/dL), r (empty), bias (mg/dL), sd_diff (mg/dL), tea_percent (%), max_abs_diff (mg/dL), outlier_multiplier (empty)
  - Salidas: slope_b (1), intercept_a (mg/dL), bias_mean_diff (mg/dL), loa_upper (mg/dL), loa_lower (mg/dL), loa_width (mg/dL), tea_abs (mg/dL), loa_margin_ratio (1), mean_abs_diff (mg/dL), outlier_threshold (mg/dL), max_abs_diff_ratio (1), proportional_error_pct (%)
  - Referencia normativa: `EXT4-CLSI-EP09` · Código fuente: `src/e4-device_compliance-08-041--st-1890.js`, `src/e4-device_compliance-08-041--st-1890.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/es/insights/st-05-or-probability-threshold-comparison-04032)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/or-probability--st-1183.js"); console.log(calculate({"prob_a":0.6,"prob_b":0.4,"events_type":"independent","prob_intersection":0.24}, {"prob_a":"empty","prob_b":"empty","prob_intersection":"empty"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/or-probability--st-1183.py'); print(m['calculate']({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
