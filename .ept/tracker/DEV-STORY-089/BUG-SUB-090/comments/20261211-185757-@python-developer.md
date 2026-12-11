Subject: V20 reader isolation hold and OP12 replay drift
Created: 2026-12-11T18:57:57
Updated: 2026-12-11T18:57:57
---
## V20 scoped checkpoint (2026-12-11)
- Architect found V19 reader mode could expose QA sequence inputs, expected wire fields and future synthetic responses to submitted Python in same interpreter. Root cause is shared process memory, so a separate JSON field alone cannot isolate private frames.
- New interim host .ept/tmp/rest089_host_v20_process_boundary_candidate/native_reader_host_v20.py, SHA-256 9830dbea8427e34c49e7483bdbe825970cf9362bb81f2df6a93084311b76d0ed, rejects reader mode before importing submitted code. Adversarial OP01 private-task control exited with reader-mode hold, no submission marker, no reader output. QA-only OP01 two-step probe exited 0 and output SHA 5c4a44a202343e9f58565aea382de3066e03917471ee70a83b2e9f6f4628c69b matches frozen QA. V19 host and frozen fixtures unchanged.
- Wider frozen replay stopped at OP12: original observed SHA 4890f648b4d4a4cfb2f75d1aaa5c136aa66a92a063227a08ee12661c539a9677; fresh V20 observed SHA c6f5126795aee3974ebbf07891956b4dae2dd01b0444480d6675f8a32f97357b. All three ResourceIterator outcome value hashes differ while request path, status and closure fields match. normalize() falls through to repr(value), which can include process-specific identity. QA must revise canonical iterator normalization and re-freeze in a new reviewed fixture cycle.
- Remaining work: Architect-reviewed separate worker/coordinator protocol, public reader task only in worker, private frames and comparison in coordinator, adversarial access controls, QA fixture replay and independent review. V20 reader mode remains held; no blind dispatch or formal verdict.
