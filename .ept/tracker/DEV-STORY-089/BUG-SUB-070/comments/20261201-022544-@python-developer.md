Subject: Developer reproduction and fix plan
Created: 2026-12-01T02:25:44
Updated: 2026-12-01T02:25:44
---
## 2026-12-01 developer plan

- Reproduced from frozen 2bf10959 observation: OP01 invokes a ConnectionClient and raises AttributeError before transport; 548 native probes share this host shape fault. Public client-behavior guide uses root FoundryClient. Windows, Python 3.11.9, SDK 1.101.0.
- In a new .ept/tmp candidate, supply the root sync or async public client under existing MockTransport. Preserve BUG-SUB-068 helper and write guards, the 90 reader hashes, and the original report. Add direct positive and negative host controls before independent review. No formal collect.
