# Research Writing Bridge

Bridge is the neutral contract repository between a Research repo and a
Writing repo. It defines versioned, verifiable contracts for moving scientific
evidence into paper-facing writing without creating a second writable source of
scientific truth.

Core rule:

> Research is the only writable source of scientific truth. Writing consumes
> immutable, provenance-bearing snapshots, maintains paper-facing mappings, and
> sends structured evidence requests and publication receipts back to Research.

Bridge is intentionally small. It stores schemas, specifications, fixtures,
compatibility metadata, and a domain-neutral reference validator. It does not
store project state, paper state, experiment state, data bytes, model bytes, or
repo-specific harness implementations.

## Contract Streams

Bridge has two independently versioned streams:

- `protocol`: evidence exchange messages.
- `chassis-spec`: shared repo conformance contracts.

The protocol stream defines:

- `evidence_snapshot`: Research -> Writing
- `evidence_request`: Writing -> Research
- `publication_receipt`: Writing -> Research

The chassis stream defines:

- repo profile semantics
- capability contract schema
- validator invariants
- generated adapter contracts
- version and compatibility rules

## Repository Map

```text
protocol/       Evidence protocol schemas and specs
chassis/        Shared conformance specs and schemas
fixtures/       Public anonymous valid/invalid fixtures
compatibility/  Version pins and compatibility matrix
proposals/      Capability RFC lifecycle records
cli/            Domain-neutral reference validator and diff CLI
tests/          Offline tests for contracts and fixtures
.github/        CI and issue/PR templates
```

See [ANATOMY.md](ANATOMY.md) for the repo boundary map and [AGENTS.md](AGENTS.md)
for agent operating rules.

## Quick Check

```bash
python -m cli.bridge validate snapshot fixtures/protocol/evidence_snapshot/v1/minimal-valid.json
python -m cli.bridge validate message fixtures/protocol/evidence_request/v1/valid-request.json
python -m cli.bridge validate message fixtures/protocol/publication_receipt/v1/valid-receipt.json
python -m cli.bridge compatibility check protocol=1.0.0 chassis=1.0.0 research=0.1.0 writing=0.1.0
python -m unittest discover -s tests
```

The CLI is a reference implementation for Bridge fixtures. Research and Writing
repos may call it from CI, but they should keep their own repo-specific hooks,
validators, adapters, and workflows.
