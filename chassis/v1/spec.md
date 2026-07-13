# Chassis Spec v1

Research and Writing should share stable bottom-layer contracts without sharing
their full professional workflows.

## Profile

Every conforming repo declares a profile:

- `research`
- `writing`

Common entry order:

```text
AGENTS.md -> .agent/AGENTS.md -> memory/current-status.md -> ANATOMY.md
```

## Consistency Tiers

1. Must match: schema, IDs, statuses, version rules, validator invariants.
2. Same contract, different implementation: hooks, validators, adapter
   generators, session and control-plane logic.
3. Never unified: Research and Writing professional domains.

## Validator Invariants

Validators must produce deterministic exit codes and machine-readable JSON for:

- anatomy drift
- capability to adapter parity
- generated-file drift
- single-writer and provenance boundaries
- version pins and compatibility

## Adapter Contract

- Generated adapters must name their canonical source.
- Claude and Codex adapters must declare identity and parity.
- Generated adapters must not be hand-edited.
- Exemptions must be explicit and auditable.
