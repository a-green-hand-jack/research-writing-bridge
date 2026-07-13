# Protocol

The protocol stream defines the evidence data plane between Research and
Writing. It is versioned independently from `chassis-spec`.

Version `1.0.0` introduces three JSON message families:

- `evidence_snapshot/v1`: immutable Research -> Writing snapshot.
- `evidence_request/v1`: Writing -> Research evidence gap request.
- `publication_receipt/v1`: Writing -> Research usage receipt.

All messages must be deterministic JSON objects. Portable identity is based on
repo identity, commit identity, message IDs, schema versions, and checksums, not
local filesystem paths.
