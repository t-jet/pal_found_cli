---
id: QUESTION-247
type: question
title: Approve exact A01 reader residual and G2/G5 rule
status: Closed
addressed_to: project-owner
created: 2026-12-11
updated: 2026-12-11
priority: High
assignee: project-owner
reporter: architect
time_spent_hours: 0.05
---

# QUESTION-247: Approve exact A01 reader residual and G2/G5 rule

## Question

Do you approve the exact four-document A01 amendment at commit 04fb34ffd50877617a1808e927222cd6666c09d1 for TESTEXEC-061, including the residual exposure and gate-credit rule below?

Option 1 (proposed): Approve one fresh controlled A01 v5 reader attempt after exact packet, host-policy, sibling/private open/list and network canaries, distinct reader/scorer, and independent QA checks. A fully passing semantic result may be labelled HOST_SCOPED_SEMANTIC with OUTER_ACTIVITY_UNOBSERVED. G2/G5 may receive credit only after complete applicable gate coverage and independent review, with the same residual and exact synthetic/live scope disclosed.

Option 2: Request revision. Keep QUESTION-225 operative; no A01 reader dispatch, HOST_SCOPED_SEMANTIC or G2/G5 credit under this draft.

## Research Done

QUESTION-246 selected the amendment route, not final acceptance. The current launcher has no trusted per-session inventory and native activity record across every outer shell/exec, web/search, browser and MCP/connector channel. A passing host-process test cannot prove local-only reliance. Reviewed BA/SA/QA text names the forbidden actions as FAIL, invalid preflight or missing result as BLOCKED, and the missing outer record as OUTER_ACTIVITY_UNOBSERVED. Frozen A01 v5 packet SHA-256 88e410427c82a4c848e1943b19ed36e1929d6810112531e9ec46b5aea664e9b9; host preflight SHA-256 5f9b7f24cc9f4e5fa872341a15284f86ec937697d8c6eca27f75529948f9fc6d. Independent BA and Tech Lead draft reviews: WORK-014 comments 20261211-155222-@ba and 20261211-155236-@tech-lead. Architect review: WORK-013 comment 20261211-155248-@architect.

Exact SHA-256: BA ce7d6c9c81a0f7ea316099550a0590454fbb43fabe0221cdbf9cf68fcdaeadfe; SA cf2450f0221bcb13300eae168c27d7091263334fc0656225c04b559547321831; QA cb58df3554fb229f2c14cd82071beb545f2f92fe905e0fa31f9913d6a03e14db; document index 75b91fbff2a921cd91d5d015daed8cc21e9d0e68d9b94fab70bdebf2151ffa1d. Isolated repository: .ept/tmp/q246_clean_packet_dec11. No release gate or reader result has been claimed.

## Acceptance Criteria

- Owner selects Option 1 or 2 and records the residual exposure and G2/G5 rule.
- If Option 1, QA still verifies exact candidate, packet, canaries, reader/scorer independence, semantic dimensions and complete gate coverage before any gate credit. Other reader cases retain QUESTION-225 activity-record requirement.
- If Option 2, revise the packet and obtain new independent review before another owner decision.
