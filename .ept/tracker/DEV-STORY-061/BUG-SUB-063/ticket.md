---
id: BUG-SUB-063
type: bug_subtask
title: Filesystem project creation omits space role prerequisite
status: Resolved
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.3
---

# Filesystem project creation omits space role prerequisite

## Defect and environment
Source review on clean local skills si10 55926d6c752c3b69b7481946ca518991347f6028; frozen foundry-platform-sdk 1.101.0. No tenant request or reader run. A10 page pal-found-filesystem/references/01-folder-project.md SHA-256 769eca6cd1b64b7c95b9cb5f2cd618ea29902b3fbaab0ea670fe599f98b45924. Frozen SDK project.py SHA-256 ec1dbe1cca41db7362a00348382f90ce4bd3725ab4202b5f7e30cd2b387fb4f3.

## Reproduce
Read project.create at page lines 91-110. Before use says only choose a space where you can create projects, organization scope and initial role grants. Search all four standalone pal-found-filesystem files for Editor, Owner and owner-like: no matching prerequisite. Compare official Projects and roles, Create projects: https://www.palantir.com/docs/foundry/security/projects-and-roles . It requires Editor or Owner on a space. Frozen SDK Project.create also declares CreateProjectNoOwnerLikeRoleGrant when no owner-like grant exists; detailed operation-contract ownership needs separate triage.

## Expected
BA-DES-015 section 3.1 requires permitted identity, access boundary and failure diagnosis locally. A10 should identify the documented space role prerequisite and tell readers how to check it before creation. Keep organization and marking controls.

## Actual
The page names no role or denial diagnosis for missing space Editor or Owner. Reader must open public source or guess permission. A10 prerequisite and recovery source dimensions FAIL. Other dimensions and isolated reader outcome remain pending under QUESTION-202 and TESTCASE-065.

## Acceptance criteria
- State exact documented space role prerequisite in standalone filesystem guidance.
- Add bounded diagnosis for insufficient space role without inventing tenant-specific grants.
- Recheck current page hash, local navigation, source meaning and isolated reader outcome before QA closure.
