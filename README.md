# anti-overengineering-skills

Persistent Claude/Cursor skill system to counter architecture overengineering while preserving strong systems thinking.

## Why this exists

This repository is designed for engineers who are strong at systems architecture and abstraction, but who may over-index on:

- premature abstraction
- framework-first design
- speculative flexibility
- generic execution engines
- configuration-heavy orchestration

The system pushes toward:

- product impact
- operational realism
- explicit tradeoffs
- maintainability under team constraints
- simple, local, understandable solutions when appropriate

## Core thesis

Sophistication is only justified when it is:

1. **earned by repeated change**
2. **affordable in operation**
3. **visible in user value or risk reduction**

If one of these is missing, prefer the boring solution.

## Architecture

This repository has a canonical authoring layer and two runtime projection layers.

```mermaid
flowchart TD
  canonical[CanonicalSkills] --> build[BuildRuntimeOutputs]
  catalogs[CatalogsAndManifests] --> build
  shared[SharedReferencesTemplatesExamples] --> build
  commands[SlashCommandWrappers] --> build
  build --> claude[RuntimeClaude]
  build --> cursor[RuntimeCursor]
```

## Directory structure

- `catalog/` - canonical manifests and routing metadata
- `skills/` - source-of-truth skill definitions
- `commands/` - thin slash command wrappers
- `docs/` - authoring and governance docs
- `scripts/` - validation and runtime output tooling
- `runtimes/claude/` - generated Claude runtime package
- `runtimes/cursor/` - generated Cursor runtime package

## Skill layers

### Layer 1 - Fast Interrupt Skills

Short, sharp interventions during design discussions:

- `abstraction-police`
- `boring-solution-finder`
- `architecture-cost-accountant`
- `change-frequency-analyzer`
- `v1-v10-separator`
- `delete-30-percent`
- `operational-complexity-check`
- `product-impact-review`

Expected output shape:

- one verdict
- one explicit tradeoff
- one simpler alternative
- one escalation condition

### Layer 2 - Deep Review Skills

Long-form design review under operational and organizational constraints:

- `abstraction-economics-review`
- `operational-realism-review`
- `framework-syndrome-review`
- `blast-radius-and-maintainability-review`
- `design-doc-stress-test`
- `principal-engineer-review-writer`

Expected output shape:

- executive verdict
- top findings ordered by severity
- operational burden scoring
- boring-vs-elegant comparison
- recommendation and cut line

## Scoring systems

Two scoring systems are shared across deep reviews:

- **Operational Complexity Score**
  - runtime indirection
  - state complexity
  - failure isolation
  - rollback difficulty
  - debuggability
  - observability burden
  - change surface area
  - test realism
  - on-call ergonomics
  - organizational load
- **Architecture Value Ratio**
  - user leverage versus complexity tax

## Detector families

Core detector families include:

- abstraction smell
- framework syndrome
- config-as-codepath
- user-would-not-notice sophistication
- v1-v10 collapse
- missing rollback story
- ownership fog
- cognitive load spike

## Slash commands

Command wrappers route to persistent skills:

- `/anti-overengineer`
- `/boring-solution`
- `/v1-v10`
- `/ops-tax`
- `/tradeoff-card`
- `/delete-30`
- `/deep-arch-review`
- `/framework-syndrome`

## Build and install

```bash
python3 scripts/validate_skills.py
python3 scripts/build_runtime_outputs.py
python3 scripts/install_claude.py --target ~/.config/claude-code/skills
python3 scripts/install_cursor.py --target ~/.cursor/skills
```

## Design principles encoded

This repository draws from:

- Rich Hickey, *Simple Made Easy*
- John Ousterhout, *A Philosophy of Software Design*
- Martin Kleppmann, *Designing Data-Intensive Applications*
- Google SRE practices
- pragmatic production engineering patterns (Amazon, Stripe, and similar)

## License

MIT