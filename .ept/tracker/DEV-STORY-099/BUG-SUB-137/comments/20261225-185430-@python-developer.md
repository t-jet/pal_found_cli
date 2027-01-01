Subject: Developer plan and isolated candidate
Created: 2026-12-25T18:54:30
Updated: 2026-12-25T18:54:30
---
## Diagnosis and plan
- At parent main 3a721ffe, Q256 Resolved triggered AT-6 restoration while LINK-02886 still blocked DEV-STORY-099. AT-1 then counted Canceled DEVOPS-056 as terminal and advanced Deployment to Resolved without deployment. Later BUG-SUB-137 creation returned story to Blocked with no saved prior status. Architect diagnosis: comment 20261225-184519-@architect.
- Fix AT-1 Deployment-to-Resolved eligibility: every required DEVOPS child must be Closed, and no incoming Blocks may remain. Keep ordinary question restore. Clear prior_status in same successful Blocked-to-other-status ticket write. Reject invalid or repeated recovery; preserve unrelated blocked metadata.
- Isolated commit 11d4d4e82af68d59a2537a2c0a21f7cd7022847d at .ept/tmp/bug137_deployment_guard is clean, descendant of parent main 3a721ffe. Four changed files: automations.py, tickets.py, test_automations.py, test_recovery.py. Prior developer reported 489 tracker tests PASS, runtime Ruff PASS and CRLF-aware diff check PASS. Git HEAD and clean worktree confirmed in this handoff. Independent TL and QA review underway.
- Live DEV-STORY-099 and Q256 status and links remain frozen. No recovery, production claim or remote publication. After reviewed fix reaches main, use Architect controlled recovery sequence, then QA live CLI readback before Q256 closure.
- Relevant document index and BUG-SUB-137, Q256, DEV-STORY-099, BUG-055 records reviewed. No additional unanswered design question identified.
