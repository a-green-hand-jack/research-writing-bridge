# Bridge Agent Contract

This repository is a contract-only Bridge between Research and Writing repos.
When working here, preserve the single-writer boundary:

- Research owns scientific claims, evidence, experiments, results, and artifact
  provenance.
- Writing owns paper-facing claims, narrative, citations, notation, rounding,
  LaTeX, submission, and release state.
- Bridge owns only domain-neutral schemas, specs, fixtures, compatibility
  metadata, and reference validation logic.

## Allowed Work

- Edit `protocol/`, `chassis/`, `fixtures/`, `compatibility/`, `proposals/`,
  `cli/`, `tests/`, and repo governance files.
- Add anonymous golden fixtures that are small, public, and fictional.
- Add domain-neutral validation, canonicalization, checksum, semantic diff, and
  compatibility checks.
- Add CI that proves Bridge contracts are self-consistent offline.

## Forbidden Work

- Do not add concrete paper, experiment, run, checkpoint, dataset, citation,
  venue, submission, or release state.
- Do not copy full Research or Writing hooks, skills, agents, or harnesses.
- Do not make Bridge mutate Research or Writing repos.
- Do not add network, push, merge, release, training, or paper-generation
  behavior to the reference CLI.
- Do not make local relative paths part of portable identity.

## Validation

Before claiming completion, run the smallest checks that prove the edited
contracts still work. For most changes:

```bash
python -m unittest discover -s tests
python -m cli.bridge fixture-runner
```

If a change affects compatibility metadata, also run:

```bash
python -m cli.bridge compatibility check protocol=1.0.0 chassis=1.0.0 research=0.1.0 writing=0.1.0
```
