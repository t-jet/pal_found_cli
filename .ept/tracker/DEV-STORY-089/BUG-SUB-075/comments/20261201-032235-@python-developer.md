Subject: Root cause before correction
Created: 2026-12-01T03:22:35
Updated: 2026-12-01T03:22:35
---
## 2026-12-01 root cause

`validate_gate` hardcodes the original v1 `submission_metadata.json` digest and compares only its inventory with the gate. The approved v3 public prompt requires a newly versioned metadata file from the same reader. Its bytes and digest necessarily change, so the reviewed flow rejects a valid v3 submission before any observation. The v2 folder presently still contains v2 metadata (SHA-256 `3079e3c09a20bc40f95522b512281fc1d746af175c9e46757e73fdc61b64dad1`, `version=v2`) despite the nominal v3 path; this is not a v3 freeze. Correction will bind the actual frozen v3 digest and check metadata version and identity, prompt hash, timestamps and 90-file inventory before execution.
