Subject: Open-stage guide correction plan
Created: 2026-11-30T20:43:18
Updated: 2026-11-30T20:43:18
---
## Reproduction and plan
- Candidate `d4bcc1a` retains `--select` as required on load, load-multiple-object-types, and load-objects-or-interfaces, while `inputs.md` says selectV2 must stand alone. This conflicts with Architect QUESTION-221 and reviewed CLI commit `bfbaa98`. No tenant or application log exists for this documentation defect; QA reproduction is source comparison in BUG-SUB-061 and TESTCASE-065.
- Read indexed SA-DES-014 REST/source design, BUG-053, QUESTION-221, and Tech Lead dependency ruling 20261130-204101. No unanswered guide question.
- In isolated skills worktree from `d4bcc1a`, change only `pal-found-ontologies/references/inputs.md` and `ontology-object-set.md`: state one nonempty selection family, selectV2-only adapter boundary, exact examples for three routes, preview on two beta routes, error and offline limits. Check headings, links, examples, diff, then hand exact commit to independent Tech Lead and QA. Do not claim tenant acceptance.
