Subject: OP04 separate worker design for independent review
Created: 2026-12-12T17:36:15
Updated: 2026-12-12T17:36:15
---
## Developer design and held verification plan (2026-12-12)

Root cause: V19 puts reader Python and QA expected objects in one interpreter. File denial cannot hide caller frames. V21-V24 separate fixture data but leave protocol/result writing reachable inside the submitted process; their worker reports cannot prove an SDK call or typed result.

Proposed OP04 path: QA freezes exact public task, fictional two-RID input, SDK 1.101.0, candidate skill hash and later reader Python hash. A confined public worker receives only those public bytes and a bounded fixture endpoint. The private QA coordinator holds response selection and scoring outside worker. The coordinator records ordered serialized request bytes from the fixture endpoint, exact selected fake 200 response bytes, call IDs and hashes, one-call budget, timeout, protocol EOF, exit and descendant cleanup. Worker output/error and interpreted typed result remain explicitly worker-reported until independent source and QA review. No raw/stream close claim for ordinary OP04; record transport completion only. No live tenant claim.

The public worker must deny private file open/list, DNS, external socket/HTTP and child egress under one reviewed OS policy. A Python patch or same-process secret is insufficient. Use exact current V5 preflight only as scoped ordinary-control evidence if its policy is retained; otherwise independently review a replacement policy. Protocol rejects surplus/malformed frames, oversized lines or totals, mismatched call order, missing EOF, timeout and nonzero exit. No expected method, request oracle, response queue or scorer fields enter worker argv/env/files/frames.

First verification: static file/hash inventory, protocol unit tests using fixed in-memory frames, and independent Architect/Tech Lead review of exact worker, coordinator, startup policy and benign fixed control plan. After approval, QA runs same-policy fixed positive and denial/timeout controls and independently checks observations. Reader-authored code remains text until QA freezes and independently reviews exact source and requests a separate authorized run. Preserve LINK-02569 and formal TESTEXEC-083 hold until independent isolation and reader run/score evidence satisfy the ticket.

Design sources: SA-DES-014 verification-and-delivery §§3.2 and 3.4, FEATURE-015 REST authoring contract, BUG-SUB-115 Architect comments 20261212-141001, 143212, 172856 and 173029, TESTEXEC-083 Architect comment 173030. No worker execution or acceptance is claimed.
