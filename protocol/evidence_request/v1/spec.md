# evidence_request v1

`evidence_request/v1` is a Writing -> Research message that describes a
paper-facing evidence gap. It does not mutate Research scientific truth.

Valid statuses:

```text
draft -> submitted -> accepted|rejected|needs-clarification -> resolved|cancelled
```

Research acceptance must be explicit. Importing a request is not acceptance.
