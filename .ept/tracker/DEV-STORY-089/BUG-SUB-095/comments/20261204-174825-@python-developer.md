Subject: 2026-12-04 developer root cause and fix plan
Created: 2026-12-04T17:48:25
Updated: 2026-12-04T17:48:25
---
## Root cause and reproduction
Reviewed scorer v2 SHA-256 c35f0efe1fe898125b8c18cddf3d78b8fcb0a676db25afaf2a3d8c89d165f5cd anchors PAGE_CITATION to colon/comma forms. The frozen v8 OP01 evidence begins with a bound `.md — Purpose and parameter meaning:` citation; source_evidence_paths raises ValueError: unrecognized page citation. QA static report SHA-256 74d4e6f7657e50b3541c492ea3c68d3a649085d16a495619c0825ea1d2406f88 records 240 native structural failures and 294 semantic PENDING. Environment: Windows PowerShell, Python 3, isolated `.ept/tmp` staged reader and frozen v8 submissions. Expected: exact page/H2 citation structurally accepted under QUESTION-230 Closed ruling; actual: punctuation rejected.

## Fix plan
Copy reviewed scorer into a new isolated `.ept/tmp` version. Extend one anchored citation parser for em dash while retaining colon/comma. Enforce canonical path, single `.md` token, bound manifest hash, exact case page and H2; keep free text pending. Add synthetic positive/negative controls and replay exact v8 240 dimensions. Preserve v2 and all frozen inputs. Route scorer hash and controls for independent Tech Lead review and QA retest. No semantic PASS or formal acceptance.
