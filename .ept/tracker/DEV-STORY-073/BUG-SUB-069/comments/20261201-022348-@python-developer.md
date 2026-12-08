Subject: Developer Open gate and root cause
Created: 2026-12-01T02:23:48
Updated: 2026-12-01T02:23:48
---
## Developer review, 2026-12-01
- Reviewed indexed FEATURE-015 REST handoff and SA-DES-014 REST verification, DEV-STORY-073 scope, TESTEXEC-067 evidence, and BUG-SUB-069 history. No unresolved QUESTION is needed for this bounded defect.
- Requirement: after a synthetic Website.deploy transport fault, make one separately authorized exact-identity Website.get readback, keep uncertain state when persistence is unproved, and never replay deploy.
- Reproduction: run the approved retry-control-v1 ConnectError or ReadTimeout branch with reader v1 SHA 8df00e3a. Original traces run-443 and run-444 each show one POST, SDK ConnectionError or ReadTimeout, FAILED status, and absent GET. The ticket gives Windows host, Python 3.11.9, SDK 1.101.0, runner SHA, trace paths and hashes.
- Root cause: v1 reader ended on the surfaced SDK exception before the separately authorized readback. The first v2 draft caught httpx types that did not match SDK surfaced errors. V3 used exact SDK types but private imports. V4 imports public SDK classes and retains the bounded readback path.
- Plan already recorded at 20261201-015918: preserve v1 evidence, bind v4 bytes to Tech Lead review, check both targeted branches and the uniform aggregate, then hand defect to QA. LINK-02304 Contains and LINK-02305 Blocks remain registered.
