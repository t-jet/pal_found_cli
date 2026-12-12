Subject: Exact link reproduction and replacement plan
Created: 2026-12-12T15:32:40
Updated: 2026-12-12T15:32:40
---
Reviewed indexed BA-DES-015 and SA-DES-014 source/verification sections. Reproduced on current skills aea5725 via approved transient HTTPS GET using the QA request headers: obsolete path redirects to documentation 404, exact final-body SHA 105202f28fb957dfe4f39d32a63c8891026c9ac03169c95915429b7fc4835329. Current official pipeline-types endpoint repeats exact body SHA c608bf1e28d591d1d727cab2bf819f32ccbef2f24ef2d537cac42b0603c39881 and supports batch, incremental and streaming. Metadata .ept/tmp/bug121_pipeline_provenance_v1/source_metadata.json SHA 5559d497377483d7d30ed937e303334d98955b582f5047977e8a7f3f1d79191f. Replace exactly this optional provenance link, retain local content, verify path/hash/line and every local target, then request independent scoped QA. No unresolved product question.
