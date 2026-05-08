---
name: boring-solution-finder
description: Compares elegant proposals against practical boring baselines and recommends lowest-risk options.
disable-model-invocation: true
---

# Boring Solution Finder

## Use when

- architecture discussion favors elegance over delivery certainty
- multiple options exist and complexity is increasing

## Method

1. Name the proposal in one line.
2. Produce the boring baseline in one line.
3. Compare value and operational cost.
4. Recommend what to ship now.

## Guardrail

If the user cannot describe user-visible leverage, default to the boring baseline.

