/* eslint-disable */
// Auto-exported from items_workspaces/ST-1183.json -> implementation.js_code
// Calculator ST-1183 | slug or-probability--st-1183 | https://www.supercalculator.top/calc/or-probability--st-1183
// Standard ref: REF-ST-05
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const probA = (inputs.prob_a !== undefined && inputs.prob_a !== null) ? Number(inputs.prob_a) : 0.6;
  const probB = (inputs.prob_b !== undefined && inputs.prob_b !== null) ? Number(inputs.prob_b) : 0.4;
  const eventType = (inputs.events_type !== undefined && inputs.events_type !== null) ? String(inputs.events_type) : 'independent';
  const probIntersectionInput = (inputs.prob_intersection !== undefined && inputs.prob_intersection !== null) ? Number(inputs.prob_intersection) : 0.24;

  const steps = [];
  let status = 'safe';
  let triggeredIdx = -1;

  // Step 0: Validate basic probability bounds [0, 1]
  if (probA < 0 || probA > 1 || probB < 0 || probB > 1) {
    status = 'critical';
    triggeredIdx = 2;
  }

  // Step 1: Determine P(A∩B)
  let pIntersect;
  if (eventType === 'independent') {
    pIntersect = probA * probB;
    steps.push({ step_no: 1, key: 'prob_intersection', formula: 'P(A∩B) = P(A) × P(B)', substituted: probA + ' × ' + probB, value: pIntersect, unit: 'dimensionless' });
  } else {
    pIntersect = probIntersectionInput;
    steps.push({ step_no: 1, key: 'prob_intersection', formula: 'P(A∩B) = user input', substituted: String(probIntersectionInput), value: pIntersect, unit: 'dimensionless' });
  }

  // Validate intersection: must satisfy 0 <= P(A∩B) <= min(P(A), P(B))
  const maxIntersect = Math.min(probA, probB);
  if (pIntersect > maxIntersect + 1e-9 || pIntersect < -1e-9) {
    status = 'critical';
    triggeredIdx = 2;
  }

  // Step 2: Inclusion-Exclusion: P(A∪B) = P(A) + P(B) - P(A∩B)
  const probOR = probA + probB - pIntersect;
  steps.push({ step_no: 2, key: 'prob_or', formula: 'P(A∪B) = P(A) + P(B) - P(A∩B)', substituted: probA + ' + ' + probB + ' - ' + pIntersect, value: probOR, unit: 'dimensionless' });

  // Step 3: P(neither A nor B) = 1 - P(A∪B)
  const probNeither = 1 - probOR;
  steps.push({ step_no: 3, key: 'prob_neither', formula: 'P(¬A ∧ ¬B) = 1 - P(A∪B)', substituted: '1 - ' + probOR, value: probNeither, unit: 'dimensionless' });

  // Step 4: P(exactly one) = P(A∪B) - P(A∩B)
  const probExactlyOne = probOR - pIntersect;
  steps.push({ step_no: 4, key: 'prob_exactly_one', formula: 'P(exactly one) = P(A∪B) - P(A∩B)', substituted: probOR + ' - ' + pIntersect, value: probExactlyOne, unit: 'dimensionless' });

  // Threshold evaluation
  if (status === 'safe') {
    if (probOR > 0.95 || probOR < 0.05) {
      status = 'warning';
      triggeredIdx = 1;
    }
  }

  return {
    outputs: {
      prob_or: Math.round(probOR * 1e6) / 1e6,
      prob_neither: Math.round(probNeither * 1e6) / 1e6,
      prob_exactly_one: Math.round(probExactlyOne * 1e6) / 1e6,
      prob_intersection_calc: Math.round(pIntersect * 1e6) / 1e6
    },
    steps: steps,
    status: status,
    triggered_threshold_index: triggeredIdx
  };
}

module.exports = { calculate };
