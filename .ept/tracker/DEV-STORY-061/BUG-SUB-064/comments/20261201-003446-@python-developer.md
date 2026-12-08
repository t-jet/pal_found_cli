Subject: Root cause and repair plan
Created: 2026-12-01T00:34:46
Updated: 2026-12-01T00:34:46
---
## Reproduction and cause
- At skills commit 55926d6, Functions SKILL.md, references/query.md, and references/inputs.md claim omitted --version resolves latest published and may select prerelease. query.md also presents --preview as optional for execute/get/stream and omits the third-party OAuth scopes. These statements conflict with Architect answer QUESTION-222 (20261201-002641), which separates frozen SDK docstrings from current API policy.
## Repair
- Describe omitted-version selection as endpoint policy that must be verified; use explicit authorized --version for repeatability. Require --preview for execute/get/stream and state exact execute/stream versus get OAuth scopes, with tenant permission still required. Update directly affected examples and DEV-STORY-061 audit current hashes/status, retain old review evidence. Leave FEATURE-012 CLI and QA expected results untouched. Verify focused docs/tests and request independent review.
