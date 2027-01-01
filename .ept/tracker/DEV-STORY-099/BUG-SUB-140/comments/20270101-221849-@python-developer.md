Subject: Developer reproduction and bounded fix plan
Created: 2027-01-01T22:18:49
Updated: 2027-01-01T22:18:49
---
## Reproduction
- At parent main a12cfcb407f964d79fa4375e73c6746e8f7685d7, `tracker/automations.py` Deployment to Resolved guard requires every DevOps child Closed. DEVOPS-056 remains Canceled; proposed Closed DEVOPS-057 therefore cannot satisfy it. Public `type-info dev_story` also states literal Closed criteria.
- Expected: one exact reviewed 056-to-057 successor mapping with same T04/T05 target may count only after DEVOPS-057 Closed, target validation, three independent reviews and no Blocks. Actual: historical canceled child blocks that path. No live status mutation was used to reproduce it.
## Plan
- Use Architect Q258 comment 20270101-221231-@architect schema and approved CLI-visible normalized body hash. Implement source-controlled effective DoD wording and strict AT-1 predicate; preserve original all-Closed route and Q257. Test positive, missing map/review/link, duplicate or changed evidence, active/wrong parent, Blocks and existing historical recovery denial.
- Isolated worktree `.ept/tmp/q258_supersession_guard` at a12 base. Python D:/app/Python/python.exe, local tracker fixture only; no network or production deployment. Initial focused automation suite 52 passed. Full suite currently 537 passed and two historical one-use recovery tests failed because their pinned engine correctly denies changed automations bytes; independent Architect review will set their regression update. No application log exists for this deterministic rule; test output is the diagnostic record.
