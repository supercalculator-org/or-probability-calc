[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0,33 à 1,58 : un écart de 383 % dans le calculateur de probabilité OR — et l’entrée qui dépasse le plafond de 1,0

[![Domain](https://img.shields.io/badge/domain-Statistics-%26-Probability-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-ST-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Quatre jeux de paramètres reproductibles gardent les trois premiers cas en sécurité, puis un cas dépendant pousse prob_or à 1,576 — un avertissement, pas une probabilité exploitable.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Statistics & Probability / 统计与概率 (`ST`) |
| Sous-catégorie | Regression & Correlation / 回归与相关 (`ST-05`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-04032` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> La même formule OR produit 0,32592 → 1,576 dimensionless (+383,55 %). Le vrai signal de seuil n’est pas l’étiquette mais le plafond : P(A∩B)=0,24 est incompatible avec P(A)=0,98 et P(B)=0,836, donc la sortie dépasse 1 et déclenche warning.

### Questions traitées dans le rapport complet

- **Que calcule le calculateur de probabilité OR ?**
- **Pourquoi le quatrième cas donne-t-il 1,576 ? Une probabilité peut-elle dépasser 1 ?**
- **Pourquoi le cas critical reste-t-il safe ?**
- **Comment reproduire ces résultats ou faire une comparaison de méthodes ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `or-probability--st-1183` | — |
| `e4-device_compliance-08-041--st-1890` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Calculateur de Probabilité OR](https://www.supercalculator.top/fr/calc/or-probability--st-1183)** — `ST-1183` / `or-probability--st-1183`
  - Entrées: prob_a (empty), prob_b (empty), events_type (-), prob_intersection (empty)
  - Sorties: prob_or (dimensionless), prob_neither (dimensionless), prob_exactly_one (dimensionless), prob_intersection_calc (dimensionless)
  - Référence normative: `REF-ST-05` · Source: `src/or-probability--st-1183.js`, `src/or-probability--st-1183.py`
- **[Calculateur CLSI EP09 de comparaison de méthodes et d'erreur totale admissible](https://www.supercalculator.top/fr/calc/e4-device_compliance-08-041--st-1890)** — `ST-1890` / `e4-device_compliance-08-041--st-1890`
  - Entrées: n (empty), mean_x (mg/dL), sd_x (mg/dL), mean_y (mg/dL), sd_y (mg/dL), r (empty), bias (mg/dL), sd_diff (mg/dL), tea_percent (%), max_abs_diff (mg/dL), outlier_multiplier (empty)
  - Sorties: slope_b (1), intercept_a (mg/dL), bias_mean_diff (mg/dL), loa_upper (mg/dL), loa_lower (mg/dL), loa_width (mg/dL), tea_abs (mg/dL), loa_margin_ratio (1), mean_abs_diff (mg/dL), outlier_threshold (mg/dL), max_abs_diff_ratio (1), proportional_error_pct (%)
  - Référence normative: `EXT4-CLSI-EP09` · Source: `src/e4-device_compliance-08-041--st-1890.js`, `src/e4-device_compliance-08-041--st-1890.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/fr/insights/st-05-or-probability-threshold-comparison-04032)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/or-probability--st-1183.js"); console.log(calculate({"prob_a":0.6,"prob_b":0.4,"events_type":"independent","prob_intersection":0.24}, {"prob_a":"empty","prob_b":"empty","prob_intersection":"empty"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/or-probability--st-1183.py'); print(m['calculate']({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
