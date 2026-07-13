# evidence_snapshot v1

`evidence_snapshot/v1` is the immutable Research -> Writing message. Research is
the only producer. Writing may import and lock it, but must not hand-edit its
contents.

## Required Envelope

- `protocol_version`: exactly `evidence_snapshot/v1`.
- `snapshot_id`: stable snapshot identity.
- `source_repo`: portable repository identity.
- `source_commit`: source Git commit SHA.
- `source_dirty`: must be `false` for a valid export.
- `created_at`: RFC 3339 timestamp.
- `producer`: exporter name and version.
- `serialization`: canonicalization and checksum algorithms.
- `checksum`: snapshot checksum over the canonical payload.

## Required Payload

- `claims`: research claims with status, scope, strength, and provenance.
- `evidence`: verified evidence records tied to claims.
- `results`: metrics or results with provenance and verification state.
- `artifacts`: table, figure, or file metadata with checksums or stable URIs.

Large bytes do not enter the snapshot. Use stable IDs, URIs, paths, checksums,
and verification instructions.

## Failure Rules

- Missing `source_commit` is invalid.
- Dirty source exports are invalid for v1.
- Dangling claim/evidence/result references are invalid.
- A planned result cannot be marked verified.
- Missing provenance for scientific assertions is invalid.
