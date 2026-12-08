Subject: Reproduction, root cause, and scoped repair plan
Created: 2026-12-05T15:29:08
Updated: 2026-12-05T15:29:08
---
## Reproduction and root cause

Compared reviewed 55926d6 against diagnostic 9644639 at SDK 1.101.0. Six DEV-STORY-073-owned paths changed: restore.py loses exact-RID pre/post reads and no-replay recovery; Resource.md replaces state decision and SDK conflict with an unsupported active-resource claim; Version.md and ThirdPartyApplication.md add response fields absent from pinned models; Folder.md and Project.md remove exact operation headings used as anchors. Four generated contract pages also regress, but the indexed authoring contract assigns those to Core DEV-STORY-069.

## Plan

Restore the six owned files from the independently reviewed 55926d6 stage onto an isolated descendant of current skills main, then review each diff against SDK source and existing design. Run standalone restore fixture and relevant 073 checks; preserve historical QA. Give Core069 owner proposed contract corrections for separate implementation. Q234 remains unresolved for final acceptance: active-resource server behavior stays UNCERTAIN. Request independent source and Tech Lead review of all 32 directly affected IDs and hash continuity for the other 16. No register or QA PASS change.
