---
id: BUG-SUB-121
type: bug_subtask
title: Pipeline overview optional source link opens documentation 404
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: Low
assignee: python-developer
reporter: qa-engineer
---

# BUG-SUB-121: Pipeline overview optional source link opens documentation 404

## Severity and affected version

Low. Skills candidate `cec592efd8ac731936610d8a5c0fee9e6137f0cf`, `.agents/skills/pal-found-dev/references/pipelines.md` SHA-256 `0127579f50191ab5899b8948875ae5d2fece3ce8613e815e89f5059f1286ea55`, line 73.

## Steps to reproduce

1. Read the exact Git page at `cec592e:.agents/skills/pal-found-dev/references/pipelines.md`; follow optional [pipeline types](https://www.palantir.com/docs/foundry/building-pipelines/types-of-pipelines).
2. Fetch the URL with `User-Agent: feature015-qa-transient/1.0`, `Accept: text/html`, `Accept-Language: en-US,en;q=0.9`, `Accept-Encoding: identity`, following redirects. At 2026-12-12T13:29:54Z, the response reported HTTP 200 but final URL `https://www.palantir.com/docs/404`, body 20,358 bytes, SHA-256 `105202f28fb957dfe4f39d32a63c8891026c9ac03169c95915429b7fc4835329`. A second same-header fetch matched. Raw HTML was discarded after hash.

## Expected behavior

The optional source link should resolve to a current Palantir documentation page that supports the pipeline-type distinction in this guide.

## Actual behavior

The link reaches the documentation 404 page. Local pipeline guidance and all 11 parsed local link targets remain available; this defect concerns optional provenance at line 73.

## Acceptance criteria

- Replace or remove the stale URL only after checking a current official source and the local claim; keep the local procedure intact.
- Bind the corrected page bytes, exact URL line and transient same-body response hash; run link and focused audit checks.
- Obtain independent QA readback before current-page URL credit. Do not infer formal reader or tenant acceptance from this fix.

## References

- TESTEXEC-061 audit map correction `20261212-152040-@qa-engineer`; TESTEXEC-062 is historically Closed and remains archival.
- Q228 approved transient retrieval/hash procedure; no raw HTML retained.
