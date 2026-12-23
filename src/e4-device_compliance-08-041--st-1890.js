/* eslint-disable */
// Auto-exported from items_workspaces/ST-1890.json -> implementation.js_code
// Calculator ST-1890 | slug e4-device_compliance-08-041--st-1890 | https://www.supercalculator.top/calc/e4-device_compliance-08-041--st-1890
// Standard ref: EXT4-CLSI-EP09
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const u = units || {};
  const num = (v, d) => {
    const n = typeof v === 'number' ? v : parseFloat(v);
    return Number.isFinite(n) ? n : d;
  };
  const FACTORS = { 'mg/dL': 1.0, 'mmol/L': 18.0182, 'g/L': 0.01, '%': 1.0, 'empty': 1.0, '1': 1.0 };
  const toSI = (key, val) => {
    const unit = u[key];
    const f = (unit && FACTORS[unit] !== undefined) ? FACTORS[unit] : 1.0;
    return val * f;
  };
  const erf = (x) => {
    const s = x < 0 ? -1 : 1;
    const ax = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * ax);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-ax * ax);
    return s * y;
  };
  const n = Math.max(2, Math.round(num(inputs.n, 40)));
  const meanX = toSI('mean_x', num(inputs.mean_x, 100));
  const sdX = Math.max(1e-9, toSI('sd_x', num(inputs.sd_x, 15)));
  const meanY = toSI('mean_y', num(inputs.mean_y, 102));
  const sdY = Math.max(1e-9, toSI('sd_y', num(inputs.sd_y, 15.5)));
  let r = num(inputs.r, 0.98);
  r = Math.min(1, Math.max(-1, r));
  const bias = toSI('bias', num(inputs.bias, 2.0));
  const sdDiff = Math.max(1e-9, toSI('sd_diff', num(inputs.sd_diff, 3.0)));
  const teaPct = Math.max(0.01, num(inputs.tea_percent, 10));
  const maxAbsDiff = Math.max(0, toSI('max_abs_diff', num(inputs.max_abs_diff, 6.0)));
  const kOut = Math.max(1, num(inputs.outlier_multiplier, 4));
  const slopeB = r * sdY / sdX;
  const interceptA = meanY - slopeB * meanX;
  const loaUpper = bias + 1.96 * sdDiff;
  const loaLower = bias - 1.96 * sdDiff;
  const loaWidth = 3.92 * sdDiff;
  const teaAbs = teaPct / 100 * meanX;
  const marginRatio = teaAbs > 0 ? Math.max(Math.abs(loaUpper), Math.abs(loaLower)) / teaAbs : 999;
  const z = bias / sdDiff;
  const phiZ = 0.5 * (1 + erf(z / Math.SQRT2));
  const meanAbsDiff = sdDiff * Math.sqrt(2 / Math.PI) * Math.exp(-0.5 * z * z) + bias * (2 * phiZ - 1);
  const outlierThreshold = kOut * Math.abs(meanAbsDiff);
  const maxRatio = outlierThreshold > 0 ? maxAbsDiff / outlierThreshold : 999;
  const propErrPct = (slopeB - 1) * 100;
  let status = 'safe';
  let idx = 0;
  if (marginRatio > 1.0 || maxRatio > 1.5) { status = 'critical'; idx = 2; }
  else if (marginRatio > 0.8 || maxRatio > 1.0) { status = 'warning'; idx = 1; }
  const steps = [
    { step_no: 1, key: 'unit_normalization', formula: 'x_SI = x * f_unit', substituted: 'n=' + n + '; mean_x=' + meanX.toFixed(4) + ' mg/dL; sd_x=' + sdX.toFixed(4) + ' mg/dL', value: meanX, unit: 'mg/dL' },
    { step_no: 2, key: 'slope_b', formula: 'b = r * s_y / s_x', substituted: r.toFixed(4) + ' * ' + sdY.toFixed(4) + ' / ' + sdX.toFixed(4), value: slopeB, unit: '1' },
    { step_no: 3, key: 'intercept_a', formula: 'a = y_bar - b * x_bar', substituted: meanY.toFixed(4) + ' - ' + slopeB.toFixed(4) + ' * ' + meanX.toFixed(4), value: interceptA, unit: 'mg/dL' },
    { step_no: 4, key: 'loa_upper', formula: 'LoA_U = d_bar + 1.96 * s_d', substituted: bias.toFixed(4) + ' + 1.96 * ' + sdDiff.toFixed(4), value: loaUpper, unit: 'mg/dL' },
    { step_no: 5, key: 'loa_lower', formula: 'LoA_L = d_bar - 1.96 * s_d', substituted: bias.toFixed(4) + ' - 1.96 * ' + sdDiff.toFixed(4), value: loaLower, unit: 'mg/dL' },
    { step_no: 6, key: 'tea_abs', formula: 'TEa_abs = TEa% * x_bar / 100', substituted: teaPct.toFixed(2) + '% * ' + meanX.toFixed(4) + ' / 100', value: teaAbs, unit: 'mg/dL' },
    { step_no: 7, key: 'loa_margin_ratio', formula: 'R = max(|LoA_U|,|LoA_L|) / TEa_abs', substituted: Math.max(Math.abs(loaUpper), Math.abs(loaLower)).toFixed(4) + ' / ' + teaAbs.toFixed(4), value: marginRatio, unit: '1' },
    { step_no: 8, key: 'mean_abs_diff', formula: 'E|d| = s_d*sqrt(2/pi)*exp(-z^2/2) + d_bar*(2*Phi(z)-1)', substituted: 'z=' + z.toFixed(4) + '; Phi(z)=' + phiZ.toFixed(4), value: meanAbsDiff, unit: 'mg/dL' },
    { step_no: 9, key: 'outlier_threshold', formula: 'T_out = k * E|d|', substituted: kOut.toFixed(2) + ' * ' + Math.abs(meanAbsDiff).toFixed(4), value: outlierThreshold, unit: 'mg/dL' },
    { step_no: 10, key: 'max_abs_diff_ratio', formula: 'R_out = |d_max| / T_out', substituted: maxAbsDiff.toFixed(4) + ' / ' + outlierThreshold.toFixed(4), value: maxRatio, unit: '1' }
  ];
  return {
    outputs: {
      slope_b: slopeB,
      intercept_a: interceptA,
      bias_mean_diff: bias,
      loa_upper: loaUpper,
      loa_lower: loaLower,
      loa_width: loaWidth,
      tea_abs: teaAbs,
      loa_margin_ratio: marginRatio,
      mean_abs_diff: meanAbsDiff,
      outlier_threshold: outlierThreshold,
      max_abs_diff_ratio: maxRatio,
      proportional_error_pct: propErrPct
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
