Subject: 2026-12-01 In Progress gate: scoped correction verified
Created: 2026-12-01T01:18:45
Updated: 2026-12-01T01:18:45
---
## Developer disposition
The bug concerns stage contamination and missing same-process fake-transport proof. Its correction is verified: the clean stage has 4,376 exact tracked Git files with zero extras; Python and Node each produced a fake-transport success and public-network denials inside the fixture process. Tech Lead reran and reviewed those controls in comment 20261201-010930-@tech-lead. QA post-reader stage verification also exited 0 (TESTEXEC-066 comment 20261201-011459-@qa-engineer). A fresh answer was frozen before scoring, then independently reviewed in TESTEXEC-066 comment 20261201-011726-@tech-lead and BUG-SUB-066 comment 20261201-011740-@tech-lead. This is the regression check for the stage and control defect.

Root cause is recorded in comment 20261201-011458-@python-developer. The documentation index, parent story and linked TESTEXEC were reviewed; no clarification question is outstanding. The ticket has 0.1 hours reported in its frontmatter. RelatesTo and Blocks links to TESTEXEC-066 remain registered.

The fresh reader scored 20/36 dimensions and 0/6 complete topics, with J4/J5 passing. Independent review attributes missing facts to reader omissions from available guide leaves; it establishes no Ontology source defect. The packet answer omitted its requested self-hash field, while QA freeze and independent hash check establish the answer bytes. QA must disposition that output gap and the reader failure. Move this scoped bug to Resolved for QA verification; preserve its Blocks link and leave TESTEXEC-066 In Progress. Do not close this bug until QA verifies closure.
