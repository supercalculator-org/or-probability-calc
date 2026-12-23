# 0.33 to 1.58: the 383% gap inside one OR Probability Calculator — and the input that breaks the 1.0 ceiling

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/insights/st-05-or-probability-threshold-comparison-04032)

## English

**Four reproducible parameter sets keep the first three runs safe, then a dependent case pushes prob_or to 1.576 — a warning, not a usable probability.**

> **Key takeaway**: The same OR formula produced 0.32592 → 1.576 dimensionless (+383.55%). The real threshold signal is not the label but the probability ceiling: P(A∩B)=0.24 is incompatible with P(A)=0.98 and P(B)=0.836, so the output exceeds 1 and triggers warning.

## One formula, four very different outputs

We stress-tested the [OR Probability Calculator](https://www.supercalculator.top/calc/or-probability--st-1183) along a threshold axis. With `prob_intersection` fixed at 0.24, we varied `prob_a`, `prob_b`, and `events_type` across four reproducible cases.

| Case | P(A) | P(B) | Type | prob_or | Engine status | vs baseline |
|---|---:|---:|---|---:|---|---:|
| safe | 0.12 | 0.234 | independent | 0.32592 | safe | 0% |
| warning | 0.42 | 0.444 | dependent | 0.624 | safe | +91.46% |
| critical | 0.75 | 0.675 | independent | 0.91875 | safe | +181.89% |
| BLOCK boundary | 0.98 | 0.836 | dependent | 1.576 | warning | +383.55% |

## The label is not the alarm; the ceiling is

All first three cases — including the one labelled critical — return safe. Only the fourth triggers warning, because 1.576 exceeds the probability maximum of 1. For dependent events, P(A∪B)=P(A)+P(B)−P(A∩B). Here the intersection must be at least 0.98+0.836−1=0.816; the supplied 0.24 is inconsistent. That 1.576 is an **extreme-case boundary reference**, not a real probability.

## Reproduce and extend

Rebuild all four rows in the [OR Probability Calculator](https://www.supercalculator.top/calc/or-probability--st-1183). For method comparison, 95% limits of agreement, and outlier checks, see the [CLSI EP09 method comparison calculator](https://www.supercalculator.top/calc/e4-device_compliance-08-041--st-1890).

**Method note**: results come from calculate(inputs, units) in implementation.js; each case takes 4 steps with `prob_intersection`=0.24. Test labels describe the design slice; engine status is the actual guardrail.

## FAQ

### What does the OR Probability Calculator compute?

It computes the union probability P(A∪B). Independent events use P(A)+P(B)-P(A)P(B); dependent events use P(A)+P(B)-P(A∩B). The four cases return 0.32592, 0.624, 0.91875, and 1.576.

### Why does case four output 1.576? Can a probability exceed 1?

No real probability can exceed 1. Case four supplies P(A)=0.98, P(B)=0.836 and a dependent intersection of 0.24, but the intersection must be at least 0.816. The inputs are inconsistent, so the formula crosses the ceiling. Treat 1.576 only as an extreme-case boundary reference.

### Why is the critical case still marked safe?

The case labels are external test slices; engine status comes from the computed value and consistency checks. The critical case outputs 0.91875, still below 1, so it stays safe. Only the fourth case triggers warning.

### How can I reproduce this or run a method comparison?

Enter the four parameter sets in the [OR Probability Calculator](https://www.supercalculator.top/calc/or-probability--st-1183). For method comparison, 95% LoA, and outlier evaluation, use the [CLSI EP09 calculator](https://www.supercalculator.top/calc/e4-device_compliance-08-041--st-1890).

---

## 简体中文

**同一公式、4 组可复现参数：独立事件一路安全，依赖事件在临界输入下把 OR 概率推到 1.576，超过概率上界。**

> **核心结论**：4 组参数让 prob_or 从 0.32592 升到 1.576（+383.55%）。前三组保持 safe，第四组触发 warning：当 P(A∩B)=0.24 与 P(A)=0.98、P(B)=0.836 不相容时，输出越过 1.0，这不是可解释概率，而是输入一致性报警。

## 同一个公式，为什么输出能差 383%？

把「回归与相关 · OR 概率 计算器」当作阈值分档压力测试台：固定 `prob_intersection=0.24`，只改 `prob_a`、`prob_b` 与 `events_type`，4 组真实参数跑出 **0.32592 → 1.576 dimensionless**，相对基线最大偏差 **+383.55%**。

| 档位 | P(A) | P(B) | 事件类型 | prob_or | 引擎状态 | 相对基线 |
|---|---:|---:|---|---:|---|---:|
| safe 安全区 | 0.12 | 0.234 | independent | 0.32592 | safe | 0% |
| warning 临界区 | 0.42 | 0.444 | dependent | 0.624 | safe | +91.46% |
| critical 超限区 | 0.75 | 0.675 | independent | 0.91875 | safe | +181.89% |
| 越界 BLOCK 边界 | 0.98 | 0.836 | dependent | 1.576 | warning | +383.55% |

## 反差不在标签，而在概率上界

前三组无论叫安全、临界还是超限，引擎都返回 safe；真正触发 warning 的是第四组，因为它输出 1.576 > 1。OR 概率 P(A∪B)=P(A)+P(B)-P(A∩B)。当 A、B 依赖且 P(A)=0.98、P(B)=0.836 时，交集至少应为 0.98+0.836-1=0.816，输入却只有 0.24，于是计算值越过概率上界。

这组的 1.576 应作为**极端工况边界参考**，不是现实概率，也不是「超限区」标签自动造成的警报；它是输入不一致的数学证据。

## 可复现与延伸

打开 [OR 概率计算器](https://www.supercalculator.top/zh-cn/calc/or-probability--st-1183) 可复现四组参数。若你在做检验方法学比对、95% LoA 与离群点判定，可继续使用 [CLSI EP09 方法学比对计算器](https://www.supercalculator.top/zh-cn/calc/e4-device_compliance-08-041--st-1890)。

**方法说明**：数据来自 implementation.js 的 calculate(inputs, units)，四组均 4 步，`prob_intersection` 固定 0.24；标签是测试设计分档，状态是引擎判定，两者不可混用。

## 常见问题

### OR 概率计算器到底算什么？

它计算并集概率 P(A∪B)。独立事件用 P(A)+P(B)-P(A)P(B)，依赖事件则用 P(A)+P(B)-P(A∩B)。本次四组输入对应 prob_or 0.32592、0.624、0.91875 与 1.576。

### 为什么第四组会出现 1.576，概率能超过 1 吗？

不能。真实概率必须在 0 到 1 之间。第四组 P(A)=0.98、P(B)=0.836，交集理论下限为 0.816，输入却给 0.24，输入不相容，导致公式输出越过上界。因此 1.576 只能当作极端工况边界参考，不是可用概率。

### 为什么标成 critical 超限区的第三组仍是 safe？

因为标签是测试设计的外部命名，引擎状态由计算值和一致性规则决定。第三组输出 0.91875，未超过 1，所以仍是 safe；只有第四组触发 warning。

### 如何复现这些结果或做方法学比对？

在 [OR 概率计算器](https://www.supercalculator.top/zh-cn/calc/or-probability--st-1183) 输入四组参数即可复现；若涉及检验方法学比对、95% LoA 与离群点判定，可使用 [CLSI EP09 计算器](https://www.supercalculator.top/zh-cn/calc/e4-device_compliance-08-041--st-1890)。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/st-05-or-probability-threshold-comparison-04032](https://www.supercalculator.top/insights/st-05-or-probability-threshold-comparison-04032)
