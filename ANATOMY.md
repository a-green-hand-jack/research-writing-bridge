# Anatomy

Bridge is a small contract repository. Its structure is deliberately shallower
than a project harness.

## Root

- `README.md`: human overview and quick validation commands.
- `AGENTS.md`: operating contract for agents.
- `ANATOMY.md`: repository map and boundary reference.
- `LICENSE`: repository license.

## Contract Surfaces

- `protocol/`: versioned evidence exchange contracts.
  - `evidence_snapshot/v1/`: immutable Research -> Writing snapshot.
  - `evidence_request/v1/`: Writing -> Research evidence gap request.
  - `publication_receipt/v1/`: Writing -> Research usage receipt.
- `chassis/`: versioned shared conformance contracts.
  - `v1/`: profile, capability, validator, adapter, and version semantics.
- `compatibility/`: protocol/chassis/repo version compatibility matrix.
- `proposals/`: capability RFCs and lifecycle records.

## Verification Surfaces

- `fixtures/`: anonymous golden fixtures grouped by contract version.
- `cli/`: reference validator and semantic diff command surface.
- `tests/`: offline contract tests.
- `.github/`: CI and contribution templates.

## Boundaries

Bridge may describe what must be proven by Research and Writing, but it must not
become either repo's runtime. Repo-specific hooks, adapters, generated files,
paper state, experiment ledgers, and release workflows stay in their owning
repos.
