Subject: Dec 4 isolated host correction and guarded A07 replay
Created: 2026-12-04T15:25:50
Updated: 2026-12-04T15:25:50
---
## Correction
Continued isolated candidate at .ept/tmp/rest089_host_dec4. ReaderGuard denies os.scandir, os.listdir and private open events while allowing the exact staged reader and runtime roots. Frozen reader v6 remains unchanged. Added reader_guard.py to the exact flow inventory and raised bounded annex subprocess timeout to 120 seconds after cold Windows 4,371-file public-tree verification took 52 seconds. Process audit is not an OS sandbox.

## Evidence
Flow manifest SHA-256 07df011a7db04c53ff7286cc390b1ac7402b25462f2d2289d118a0be8fb10570. Reader guard SHA-256 78a596cd7eacf7fcb5b00811e4d3d23baf73dca0dda9ee38f1b06c7460e41563. guard_controls.py passed private scandir/listdir, private and external file, path alias, missing target, DNS, socket, HTTP and child denials; public reader and SDK imports passed. Frozen v6 A07 replay .ept/tmp/rest089_host_dec4/a07_v6_rerun_dec4.json SHA-256 b99ac96ad09e9de98adae83178ade874a821797fda6d1d08a2be1749db284db2 returned nine matching real guard events, all five fixture targets existed. Rev7 preflight passed 32 bound files. OWASP review: no credentials or network on import; path resolution and exact inventory enforced; only output file writable; egress and child attempts denied.

## Next
Independent Tech Lead must review exact flow bytes before QA formal collect and retest. No 49-case acceptance or semantic scoring claimed.
