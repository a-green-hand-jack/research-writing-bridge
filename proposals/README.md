# Proposals

Bridge capability proposals use this lifecycle:

```text
local -> candidate -> proposed -> provisional -> stable -> deprecated -> retired
```

A capability should be promoted into Bridge only when all gates pass:

- two real consumers exist
- the contract is domain-neutral
- the interface is more stable than the implementation
- valid and invalid fixtures exist
- ownership, versioning, and exemptions are explicit

If sharing requires copying repo-specific implementation, leave the capability
in the source repo and record the rejection reason here.
