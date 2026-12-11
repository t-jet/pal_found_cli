Subject: Separate worker and coordinator plan
Created: 2026-12-11T19:28:02
Updated: 2026-12-11T19:28:02
---
## Reproduction and fix plan (2026-12-11)
- V19 reader mode loads QA sequence, responses and expected trace into the same Python interpreter as submitted code. A submission can inspect caller frames and globals. ReaderGuard file denial cannot hide those objects. Architect TESTEXEC-083 comment 185610 and BUG-SUB-090 comment 185619 identify exact failure. Environment: Windows project .venv, SDK 1.101.0 synthetic MockTransport and 4,371-file public reader stage; no live tenant. Existing V20 interim host fails closed before reader import.
- Build a new versioned public-only worker process and private QA coordinator under .ept/tmp. Worker receives one reviewed public task and permitted code/assets; coordinator alone reads selected expected frames. Worker sends bounded SDK request metadata over line IPC, coordinator validates order/path/body and returns one selected synthetic response. Worker records result/error and closure; coordinator writes immutable observation.
- Test adversarial submission for frame/global/private file lookup, surplus calls and outbound DNS/socket/HTTP/child attempts. Test one approved synthetic call, missing response and budget limits. Bind worker/coordinator hashes, exact public/private inventories and outputs. Preserve frozen V19/V20/Bug114. Independent QA, Tech Lead and Architect review before closure. Q249/Q225 acceptance choices and blind-reader dispatch remain separate.
