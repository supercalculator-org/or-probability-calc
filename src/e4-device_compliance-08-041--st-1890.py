# Auto-exported from items_workspaces/ST-1890.json -> implementation.python_code
# Calculator ST-1890 | slug e4-device_compliance-08-041--st-1890 | https://www.supercalculator.top/calc/e4-device_compliance-08-041--st-1890
# Standard ref: EXT4-CLSI-EP09
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    u = units or {}
    def num(v, d):
        try:
            n = float(v)
            return n if math.isfinite(n) else d
        except (TypeError, ValueError):
            return d
    FACTORS = {'mg/dL': 1.0, 'mmol/L': 18.0182, 'g/L': 0.01, '%': 1.0, 'empty': 1.0, '1': 1.0}
    def to_si(key, val):
        unit = u.get(key)
        f = FACTORS.get(unit, 1.0) if unit else 1.0
        return val * f
    n = max(2, int(round(num(inputs.get('n'), 40))))
    mean_x = to_si('mean_x', num(inputs.get('mean_x'), 100))
    sd_x = max(1e-9, to_si('sd_x', num(inputs.get('sd_x'), 15)))
    mean_y = to_si('mean_y', num(inputs.get('mean_y'), 102))
    sd_y = max(1e-9, to_si('sd_y', num(inputs.get('sd_y'), 15.5)))
    r = num(inputs.get('r'), 0.98)
    r = min(1.0, max(-1.0, r))
    bias = to_si('bias', num(inputs.get('bias'), 2.0))
    sd_diff = max(1e-9, to_si('sd_diff', num(inputs.get('sd_diff'), 3.0)))
    tea_pct = max(0.01, num(inputs.get('tea_percent'), 10))
    max_abs_diff = max(0.0, to_si('max_abs_diff', num(inputs.get('max_abs_diff'), 6.0)))
    k_out = max(1.0, num(inputs.get('outlier_multiplier'), 4))
    slope_b = r * sd_y / sd_x
    intercept_a = mean_y - slope_b * mean_x
    loa_upper = bias + 1.96 * sd_diff
    loa_lower = bias - 1.96 * sd_diff
    loa_width = 3.92 * sd_diff
    tea_abs = tea_pct / 100.0 * mean_x
    margin_ratio = max(abs(loa_upper), abs(loa_lower)) / tea_abs if tea_abs > 0 else 999.0
    z = bias / sd_diff
    phi_z = 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
    mean_abs_diff = sd_diff * math.sqrt(2.0 / math.pi) * math.exp(-0.5 * z * z) + bias * (2.0 * phi_z - 1.0)
    outlier_threshold = k_out * abs(mean_abs_diff)
    max_ratio = max_abs_diff / outlier_threshold if outlier_threshold > 0 else 999.0
    prop_err_pct = (slope_b - 1.0) * 100.0
    status = 'safe'
    idx = 0
    if margin_ratio > 1.0 or max_ratio > 1.5:
        status = 'critical'
        idx = 2
    elif margin_ratio > 0.8 or max_ratio > 1.0:
        status = 'warning'
        idx = 1
    steps = [
        {'step_no': 1, 'key': 'unit_normalization', 'formula': 'x_SI = x * f_unit', 'substituted': 'n=' + str(n) + '; mean_x=' + format(mean_x, '.4f') + ' mg/dL; sd_x=' + format(sd_x, '.4f') + ' mg/dL', 'value': mean_x, 'unit': 'mg/dL'},
        {'step_no': 2, 'key': 'slope_b', 'formula': 'b = r * s_y / s_x', 'substituted': format(r, '.4f') + ' * ' + format(sd_y, '.4f') + ' / ' + format(sd_x, '.4f'), 'value': slope_b, 'unit': '1'},
        {'step_no': 3, 'key': 'intercept_a', 'formula': 'a = y_bar - b * x_bar', 'substituted': format(mean_y, '.4f') + ' - ' + format(slope_b, '.4f') + ' * ' + format(mean_x, '.4f'), 'value': intercept_a, 'unit': 'mg/dL'},
        {'step_no': 4, 'key': 'loa_upper', 'formula': 'LoA_U = d_bar + 1.96 * s_d', 'substituted': format(bias, '.4f') + ' + 1.96 * ' + format(sd_diff, '.4f'), 'value': loa_upper, 'unit': 'mg/dL'},
        {'step_no': 5, 'key': 'loa_lower', 'formula': 'LoA_L = d_bar - 1.96 * s_d', 'substituted': format(bias, '.4f') + ' - 1.96 * ' + format(sd_diff, '.4f'), 'value': loa_lower, 'unit': 'mg/dL'},
        {'step_no': 6, 'key': 'tea_abs', 'formula': 'TEa_abs = TEa% * x_bar / 100', 'substituted': format(tea_pct, '.2f') + '% * ' + format(mean_x, '.4f') + ' / 100', 'value': tea_abs, 'unit': 'mg/dL'},
        {'step_no': 7, 'key': 'loa_margin_ratio', 'formula': 'R = max(|LoA_U|,|LoA_L|) / TEa_abs', 'substituted': format(max(abs(loa_upper), abs(loa_lower)), '.4f') + ' / ' + format(tea_abs, '.4f'), 'value': margin_ratio, 'unit': '1'},
        {'step_no': 8, 'key': 'mean_abs_diff', 'formula': 'E|d| = s_d*sqrt(2/pi)*exp(-z^2/2) + d_bar*(2*Phi(z)-1)', 'substituted': 'z=' + format(z, '.4f') + '; Phi(z)=' + format(phi_z, '.4f'), 'value': mean_abs_diff, 'unit': 'mg/dL'},
        {'step_no': 9, 'key': 'outlier_threshold', 'formula': 'T_out = k * E|d|', 'substituted': format(k_out, '.2f') + ' * ' + format(abs(mean_abs_diff), '.4f'), 'value': outlier_threshold, 'unit': 'mg/dL'},
        {'step_no': 10, 'key': 'max_abs_diff_ratio', 'formula': 'R_out = |d_max| / T_out', 'substituted': format(max_abs_diff, '.4f') + ' / ' + format(outlier_threshold, '.4f'), 'value': max_ratio, 'unit': '1'}
    ]
    return {
        'outputs': {
            'slope_b': slope_b,
            'intercept_a': intercept_a,
            'bias_mean_diff': bias,
            'loa_upper': loa_upper,
            'loa_lower': loa_lower,
            'loa_width': loa_width,
            'tea_abs': tea_abs,
            'loa_margin_ratio': margin_ratio,
            'mean_abs_diff': mean_abs_diff,
            'outlier_threshold': outlier_threshold,
            'max_abs_diff_ratio': max_ratio,
            'proportional_error_pct': prop_err_pct
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'n': 40, 'mean_x': 100, 'sd_x': 15, 'mean_y': 102, 'sd_y': 15.5, 'r': 0.98, 'bias': 2, 'sd_diff': 3, 'tea_percent': 10, 'max_abs_diff': 6, 'outlier_multiplier': 4}, {'n': 'empty', 'mean_x': 'mg/dL', 'sd_x': 'mg/dL', 'mean_y': 'mg/dL', 'sd_y': 'mg/dL', 'r': 'empty', 'bias': 'mg/dL', 'sd_diff': 'mg/dL', 'tea_percent': '%', 'max_abs_diff': 'mg/dL', 'outlier_multiplier': 'empty'}), ensure_ascii=False, indent=2))
