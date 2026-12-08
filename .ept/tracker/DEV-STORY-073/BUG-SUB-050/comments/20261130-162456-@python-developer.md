Subject: Reproduced missing Governance anchors and fix plan
Created: 2026-11-30T16:24:56
Updated: 2026-11-30T16:24:56
---
## Investigation and fix plan
- Candidate: skills `a5a5d4b`, SDK 1.101.0. `Folder.md` SHA-256 `7e5da547...` and `Project.md` SHA-256 `a0d28796...` match BUG-SUB-050. Focused heading searches both exit 1: zero matching headings for ten listed methods. Contract links and existing procedure prose remain present.
- Root cause: Folder uses numbered procedure links; Project uses table rows. Neither format creates method fragments, so C063-02 revision 3 cannot navigate directly to the operation behavior.
- Add exact method headings while retaining the current procedure meaning and contract links. Add a focused ten-ID anchor regression with removal and duplicate-heading negatives, then run REST-073 and local-link checks. Preserve frozen formal reports; this story has no historical PASS operation on these two pages.
- Request independent Tech Lead review and QA retest on the committed page hashes. No isolated reader run or tenant claim.
