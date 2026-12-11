---
id: QUESTION-207
type: question
title: Decide reviewed scanner route and owner before filelock exceptions expire
status: Closed
addressed_to: architect
created: 2026-11-30
updated: 2026-12-11
priority: High
assignee: architect
reporter: devops-engineer
due_date: 2026-12-01
time_spent_hours: 0.05
---

# QUESTION-207: Decide reviewed scanner route and owner before filelock exceptions expire

## Question
By 2026-12-01 UTC, what specific reviewed next-step decision and accountable owner should take QUESTION-200's pip-audit prototype toward a permitted candidate, or what project-owner escalation is required if acceptance cannot be achieved before 2026-12-02 00:00 UTC? Identify required authorization, security and compatibility reviewers, and executable acceptance criteria. This is a new deadline and implementation-authority question, not a request to repeat QUESTION-200's prototype recommendation.

## Research Done
Read TASK-025 links/comments, QUESTION-200 answer, BUG-051, document index, WORK-007 release-pin plan and local tool security configuration. TASK-025 comment 20261130-100106-@devops-engineer records public PyPI release URLs, exact upload dates, local version-constraint evidence and the prior 2026-11-23 resolver result. On 2026-11-30 latest Safety 3.8.1 requires filelock<4.0, incompatible with patched >=4.2.1; local checkout still contains all three exceptions expiring 2026-12-02 UTC. QUESTION-200 accepted a bounded Windows prototype only, not a CI or policy change. No open child question existed at creation.

## Acceptance Criteria
- Architect identifies the authorization, accountable owner, and next reviewed route, or identifies a concrete project-owner escalation for an unachievable deadline.
- Architect specifies independent security and compatibility review and measurable acceptance while maintaining the full installed-environment scan, scanner dependencies, blocking unsuppressed findings and expired entries, existing nltk policy, Bandit and all other gates.
- No forced incompatible bounds, waiver, extension, downgrade, narrowed scan, source change or shared-infrastructure change is authorized by this question. Independent QA, negative cases, fresh candidate and merged-main eight-check proof and source/pin evidence remain required before removal. If no approved fix passes by expiry, security remains blocking.

## Related Documentation
.ept/docs/document_index.md; .ept/docs/deliverables/qa/WORK-007-release-pin-plan.md; TASK-025 comment 20261130-100106-@devops-engineer; QUESTION-200 architect answer 20261123-160744-@architect.

## Parent Status
TASK-025 prior status In Progress; the decision blocks continuation beyond the user-authorized bounded evidence check. Blocks LINK-02153 and Question LINK-02154.
