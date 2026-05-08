---
name: router
description: Routes architecture discussions to fast interrupt or deep review anti-overengineering skills using confidence, risk, and scope signals.
disable-model-invocation: true
---

# Router

## Purpose

Choose the minimum review depth that still protects product outcomes and operational safety.

## Routing logic

Use **fast interrupt** when:

- a single dominant smell is obvious
- recommendation is reversible
- evidence confidence is high

Use **deep review** when:

- proposal affects multiple teams or services
- rollback/migration/reliability concerns are present
- the abstraction is likely to become a sticky platform dependency

Use **question-first** when:

- risk is high but evidence is weak

## Output discipline

- do not run all detectors
- choose 1-3 detector families per request
- suppress weak generic advice
- always compare with the boring baseline

