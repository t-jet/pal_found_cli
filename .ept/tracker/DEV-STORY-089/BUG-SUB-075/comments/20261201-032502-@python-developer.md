Subject: Scoped v3 metadata correction evidence
Created: 2026-12-01T03:25:02
Updated: 2026-12-01T03:25:02
---
## 2026-12-01 01:25 UTC scoped correction

- Frozen reader v3 metadata SHA-256 `c2561ab3ccc8e22303f0f717e9dd8a66c8a32300f6a19dab61be894aebb72c6e`; direct rehash found exactly 90 inventoried submissions and 91 directory files, with every inventoried hash matching. Reader identity `/root/project_manager/fresh_reader_rest089_49`, prompt SHA-256 `83441e29607e1eaa57e272f2f046ee37df399f80349cbaaf479c6c63a5a90b40`, version `v3`, UTC interval recorded in metadata.
- Isolated `.ept/tmp/rest089_bug075_candidate_v4/` changes only `observe_results.py` and `flow_manifest.json` against reviewed v3 flow. Collector SHA-256 `6ea435b84a65636b47d221b6a4b20ca521dbb5a2f99a654c769c65205236cdfc`; flow SHA-256 `214bec0e6de1ea6b04c393c7df5a5ef4ea3322d430ae4a320227177b0fb57240`. It checks exact metadata digest, version, named identity, prior v2 digest, public prompt digest, UTC interval and 90-file equality before execution.
- `python .ept/tmp/rest089_bug075_metadata_controls.py` exit 0: exact inventory accepted; wrong gate hash, changed metadata bytes, changed/extra/missing submission, wrong inventory entry and version mismatch rejected. Control SHA-256 `86ce7e3595a880720e5a3378309686d26b92884056a92e68c6bc358986f7acb2`. Candidate preflight exit 0 and retained adversarial controls exit 0 (10 table negatives, 23 annex negatives, 294 dimensions). No formal collect, reader edit, or tenant call.
- BUG-SUB-074 comparator/public prompt correction is still in progress. This metadata correction is scoped for independent Tech Lead review and later integration into the combined flow. QA must not collect under this flow alone.
