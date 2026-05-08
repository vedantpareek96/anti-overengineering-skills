---
name: v1-v10-separator
description: Separates immediate v1 needs from speculative v10 architecture and recommends staged evolution.
disable-model-invocation: true
---

# V1 V10 Separator

## Use when

- v1 proposals include platform-scale architecture

## Method

- mark each component as `v1-required`, `v1-optional`, or `v10-defer`
- force a minimal shippable architecture
- keep one intentional extension seam only

## Output

- what to ship now
- what to defer
- what evidence is needed to revisit deferred items

