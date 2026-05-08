# Detector Families

## abstraction-smell

Signals:
- abstraction with one implementation and one caller
- generic names hiding specific behavior
- pass-through wrappers

Default question:
- "What repeated change pattern has already earned this abstraction?"

## framework-syndrome

Signals:
- architecture mirrors framework pattern instead of problem constraints
- platform layer introduced before second tenant

Default question:
- "Is this solving a current bottleneck or anticipating a hypothetical one?"

## user-would-not-notice

Signals:
- sophistication has weak user-visible effect
- complexity increases without clear metric movement

Default question:
- "What would materially improve for the user if we ship this?"

## v1-v10-collapse

Signals:
- v1 plan includes v10 scalability features
- broad extension points with no short-term consumers

Default question:
- "What is the minimal v1 that preserves correctness and learning speed?"

## rollback-missing

Signals:
- no concrete rollback path
- unclear migration reversibility

Default question:
- "If this fails in production, how do we revert safely within one hour?"

