# Architecture Value Ratio

Use this when a design proposal introduces new abstraction layers.

## Inputs

- `user_leverage` (0-4): how much user-visible value improves
- `risk_reduction` (0-4): how much reliability/safety risk drops
- `change_evidence` (0-4): strength of historical repeated-change signal
- `maintainability_gain` (0-4): net reduction in cognitive load
- `complexity_tax` (0-4): increase in operational/cognitive burden

## Formula

`value_ratio = (user_leverage + risk_reduction + change_evidence + maintainability_gain) / max(1, complexity_tax)`

## Heuristic

- `>= 3.0`: abstraction is likely justified
- `1.5 - 2.9`: justify with concrete mitigations
- `< 1.5`: prefer the boring baseline

