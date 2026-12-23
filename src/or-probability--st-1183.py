# Auto-exported from items_workspaces/ST-1183.json -> implementation.python_code
# Calculator ST-1183 | slug or-probability--st-1183 | https://www.supercalculator.top/calc/or-probability--st-1183
# Standard ref: REF-ST-05
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    prob_a = inputs.get('prob_a', 0.6)
    prob_b = inputs.get('prob_b', 0.4)
    event_type = inputs.get('events_type', 'independent')
    prob_intersection_input = inputs.get('prob_intersection', 0.24)

    steps = []
    status = 'safe'
    triggered_idx = -1

    # Validate basic probability bounds
    if prob_a < 0 or prob_a > 1 or prob_b < 0 or prob_b > 1:
        status = 'critical'
        triggered_idx = 2

    # Step 1: Determine P(A∩B)
    if event_type == 'independent':
        p_intersect = prob_a * prob_b
        steps.append({
            'step_no': 1,
            'key': 'prob_intersection',
            'formula': 'P(A∩B) = P(A) × P(B)',
            'substituted': f'{prob_a} × {prob_b}',
            'value': p_intersect,
            'unit': 'dimensionless'
        })
    else:
        p_intersect = prob_intersection_input
        steps.append({
            'step_no': 1,
            'key': 'prob_intersection',
            'formula': 'P(A∩B) = user input',
            'substituted': str(prob_intersection_input),
            'value': p_intersect,
            'unit': 'dimensionless'
        })

    # Validate intersection bounds
    max_intersect = min(prob_a, prob_b)
    if p_intersect > max_intersect + 1e-9 or p_intersect < -1e-9:
        status = 'critical'
        triggered_idx = 2

    # Step 2: Inclusion-Exclusion Principle
    prob_or = prob_a + prob_b - p_intersect
    steps.append({
        'step_no': 2,
        'key': 'prob_or',
        'formula': 'P(A∪B) = P(A) + P(B) - P(A∩B)',
        'substituted': f'{prob_a} + {prob_b} - {p_intersect}',
        'value': prob_or,
        'unit': 'dimensionless'
    })

    # Step 3: P(neither)
    prob_neither = 1 - prob_or
    steps.append({
        'step_no': 3,
        'key': 'prob_neither',
        'formula': 'P(¬A ∧ ¬B) = 1 - P(A∪B)',
        'substituted': f'1 - {prob_or}',
        'value': prob_neither,
        'unit': 'dimensionless'
    })

    # Step 4: P(exactly one)
    prob_exactly_one = prob_or - p_intersect
    steps.append({
        'step_no': 4,
        'key': 'prob_exactly_one',
        'formula': 'P(exactly one) = P(A∪B) - P(A∩B)',
        'substituted': f'{prob_or} - {p_intersect}',
        'value': prob_exactly_one,
        'unit': 'dimensionless'
    })

    # Threshold evaluation
    if status == 'safe':
        if prob_or > 0.95 or prob_or < 0.05:
            status = 'warning'
            triggered_idx = 1

    return {
        'outputs': {
            'prob_or': round(prob_or, 6),
            'prob_neither': round(prob_neither, 6),
            'prob_exactly_one': round(prob_exactly_one, 6),
            'prob_intersection_calc': round(p_intersect, 6)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered_idx
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'prob_a': 0.6, 'prob_b': 0.4, 'events_type': 'independent', 'prob_intersection': 0.24}, {'prob_a': 'empty', 'prob_b': 'empty', 'prob_intersection': 'empty'}), ensure_ascii=False, indent=2))
