---
name: abstraction-police
description: Detects unearned abstractions and speculative flexibility, then recommends explicit local alternatives.
disable-model-invocation: true
---

# Abstraction Police

## Use when

- proposals introduce generic interfaces, strategy layers, or engines early
- "future-proofing" is used as justification without change evidence

## Questions

1. What repeated change pattern already exists?
2. Who is the second concrete consumer?
3. What does this hide besides naming indirection?

## Output

- one-sentence verdict
- boring alternative
- explicit tradeoff
- deep-review escalation condition

