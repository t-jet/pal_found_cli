Subject: GroupMember combined public packet versus v2 verifier
Created: 2026-12-16T13:30:22
Updated: 2026-12-16T13:30:22
---
## F071-09 and F071-11 formal schema HOLD

Independent technical receipts at 672f645 passed scoped review DEV-065 20261216-132917-@architect. Before source/semantic packaging, read current formal_domains.py verify_supplements at a7 descendant. It requires per-row packet.case_id, packet.extracted_skill_hash_inventory_sha256, packet.public_task_sha256 and task.case_id; it also rejects reuse of nested packet/task/skill_inventory paths across rows. The original independently approved combined public packet SHA-256 854f37c7 has task.case_ids with both IDs, packet.skill_inventory_sha256 and packet.task_sha256, and a per-ID new_contract_sha256 map. Those exact bytes were supplied to the reader. A post-run per-ID packet reconstruction would misstate supplied inputs. HOLD source/semantic formal receipt drafts pending Architect and Tech Lead choice: narrowly accommodate the reviewed coherent multi-ID original packet in verifier/schema, or run fresh per-ID readers. Preserve prior technical run, original packet and answer unchanged. No 14-ID manifest, operation admission or G7 claim.
