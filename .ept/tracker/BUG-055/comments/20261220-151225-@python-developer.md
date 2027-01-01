Subject: Root cause before fix
Created: 2026-12-20T15:12:25
Updated: 2026-12-20T15:12:25
---
## Root cause
`_process_rule` rereads parent after each automatic rule. A QA-child closure can fire QA→Deployment, then same pass can immediately fire Deployment→Resolved when preexisting DEVOPS children are terminal. This skips Deployment review and target verification. DEV-STORY-099 shows that sequence; no release occurred. Current Resolved exit lists invalid In Progress and lacks safe Deployment recovery. I will constrain automatic progression to one stage per event and add a validated recovery path with regression cases.
