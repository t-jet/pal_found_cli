Subject: Get/List register provenance readback at a7
Created: 2026-12-16T12:04:40
Updated: 2026-12-16T12:04:40
---
## Current register readback
- Candidate a7a959e857cc6c2cf8da1e30e10b52fcce3a7c06: OntologyObject.get and .list top-level behavior hashes and current semantic review hashes both match guide SHA-256 e551e78fd94b0b5d4d334b188bfa325cdb19e3905991e2937b428a5cf3e1509a. Both example hashes match their current files. independent_qa_status stays pending.
- b378e3222e4b6e859e612f54768a0a9af9094bb64a0dc6cd71abb437ad350bf2 belongs only to prior_semantic_review_evidence at historical candidate 5d50cf8eade90419c481c93612fb1d8ce36f10a9. Keep it unchanged. No register edit or reader rerun needed for this pointer check.
- Focused two-row hash/status check PASS. Published formal-domain test reaches six unrelated Build operations missing current asset delta evidence; it does not report a Get/List mismatch. Historical 22-operation QA and current scoped Get/List trials remain separate. QA should independently verify current pointers before any formal promotion.
