Subject: 2026-12-01 host guard root cause and fix plan
Created: 2026-12-01T04:08:10
Updated: 2026-12-01T04:08:10
---
## Reproduction and root cause
QA diagnostic SHA-256 747fb592725b6941b3c22d2775f74db2de9ebe44534744de974fb7551767c2db ran frozen v5 A07 under host SHA-256 b03f81a23298abc807dbb537054b4f55f4991bee18902ffa8fb587737797021b. Internal documents and repository test directory probes returned denied=false; other seven returned true. Python 3.11 Path.iterdir emits os.listdir. Host audit hook handles open, socket and child events, omits os.listdir/os.scandir, and returns early for paths outside workspace. Reader catches every exception, so a missing path can appear denied without an actual guard event. Tech Lead classified these defects in comment 20261201-040612.
## Plan
1. Copy reviewed v6 flow into a new isolated v7 candidate. Preserve frozen reader and old reports. Bind exact v5 metadata/inventory.
2. Restrict file and directory access to explicit public reader, submission, SDK and Python runtime roots. Capture host-denial events privately. Reject fabricated, unrelated and missing-path A07 booleans. Apply same boundary to native host.
3. Normalize only semantically equivalent public A07 surface labels in comparator; require nine unique categories and host event evidence.
4. Run positive public reader and SDK controls plus private directory, external file, DNS, HTTP, socket, child, alias, duplicate and false-denial negatives. Re-run revision 7 preflight and prior comparator controls. Request independent Tech Lead review before QA collect.
No tenant or formal 49-case execution in this developer step.
