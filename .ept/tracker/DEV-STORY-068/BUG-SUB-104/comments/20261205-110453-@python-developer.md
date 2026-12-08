Subject: Tracker access pattern corrected
Created: 2026-12-05T11:04:53
Updated: 2026-12-05T11:04:53
---
## Tracker access correction

A parent repository `git status --short` command enumerated `.ept/tracker/` filenames while checking worktree cleanliness. No tracker file contents were read or used. Stopped parent-wide status; all ticket details, comments, links and workflow transitions were subsequently read through the documented tracker CLI. Git status and diffs for this fix were confined to isolated skills worktree.
