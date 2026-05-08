# Operational Complexity Score

Score each dimension from 0 to 4.

- `runtime_indirection`: hidden routing layers and dynamic policy execution
- `state_complexity`: mutable state spread, sync rules, reconciliation burden
- `failure_isolation`: local failure containment versus cross-system impact
- `deploy_rollback_difficulty`: migration, sequencing, reversibility
- `debuggability`: time-to-root-cause under incident pressure
- `observability_burden`: amount of custom telemetry needed to understand behavior
- `change_surface_area`: number of files/teams touched by routine changes
- `test_realism`: confidence that tests represent production behavior
- `on_call_ergonomics`: responder clarity and runbook quality
- `organizational_load`: onboarding curve and bus factor

## Interpretation

- `0-12`: low operational tax
- `13-24`: medium, requires explicit mitigation
- `25-32`: high, likely overengineered for current scope
- `33-40`: critical, reject unless this is core platform work

