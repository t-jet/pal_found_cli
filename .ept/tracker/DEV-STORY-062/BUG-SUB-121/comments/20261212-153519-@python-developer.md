Subject: Exact one-line candidate and focused regression
Created: 2026-12-12T15:35:19
Updated: 2026-12-12T15:35:19
---
Local correction ce48e370f2f34adf8410caf1a7e888a13c514e9a on aea5725 replaces exactly the optional source URL at pipelines.md:73. Old page 0127579f50191ab5899b8948875ae5d2fece3ce8613e815e89f5059f1286ea55, new page f5a922b4ad6c7db6aec1a1e375458aaa1c7b8727884053709745b8bef39148a3. Current official page supports the three pipeline categories and repeated identical same-body SHA c608bf1e28d591d1d727cab2bf819f32ccbef2f24ef2d537cac42b0603c39881. Candidate evidence .ept/tmp/bug121_pipeline_provenance_v1/candidate_evidence.json SHA 42125d9597af6808883722b695b01c7cef5bf3e641530a83a28f487c503daddc. Exact one-line delta, 11/11 local paths, git diff --check and four focused docs/URL scanner tests passed (48.73s test wall time). QA independent scoped readback 20261212-153503-@qa-engineer. Release audit reanchor and exact review remain separate.
