# Principles

## Simplicity over intertwining

- Prefer composable, local reasoning over tightly braided logic.
- Treat "easy to write today" and "simple to maintain later" as different concerns.

## Strategic programming over tactical momentum

- Working code is not sufficient if it raises long-term cognitive load.
- Invest where the decision changes future change velocity and incident risk.

## Deep modules, shallow interfaces

- Abstractions should hide substantial complexity, not add naming indirection.
- Avoid wrapper layers that only pass through behavior.

## Operability as a first-class requirement

- Design for deployment, rollback, observability, and incident response from day one.
- A design that is elegant in the happy path but unclear under failure is incomplete.

## Default to boring

- Choose the simplest implementation that meets current constraints.
- Escalate sophistication only when there is repeated evidence of need.

