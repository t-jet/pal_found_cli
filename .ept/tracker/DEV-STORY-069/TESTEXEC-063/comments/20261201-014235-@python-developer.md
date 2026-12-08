Subject: C063-09 prospective source-led addendum v5
Created: 2026-12-01T01:42:35
Updated: 2026-12-01T01:42:35
---
## C063-09 expectation addendum, 2026-12-01

- Preserve Closed TESTCASE-063 revision 4 and all earlier reader/execution records. For SDK 1.101.0 SqlQuery.get_results, the submitted serialization format controls returned bytes, while the ordinary SDK wrapper is always ArrowTableResponse. Valid Parquet bytes therefore fail ordinary to_pyarrow with ArrowInvalid; this is the expected source behavior, not a result-format failure.
- Corrected prospective check: Arrow IPC ordinary conversion succeeds; Parquet raw decode or bounded streaming yields complete bytes that a Parquet reader parses. Empty ordinary payload returns None. Missing converter raises ImportError; malformed nonempty bytes fail parsing. Raw and streaming responses close on all paths.
- BUG-SUB-067 owns guide correction. Local offline probe .ept/tmp/bug067_sql_probe.py produced .ept/tmp/bug067_sql_probe.json SHA256 2461cb60af877d3342cfb3d695fc7d90de1e4670da20d8bfef171dd80431199b: six cases passed, eight fake responses closed, DNS denied before and after. Formal C063-09 verdict remains QA-owned and pending independent review; this addendum does not rewrite a historical PASS.
