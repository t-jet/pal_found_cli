Subject: Developer plan and root cause
Created: 2026-11-30T22:25:59
Updated: 2026-11-30T22:25:59
---
## Root cause and plan
- At si10 `55926d6c`, the A10 project.create guide uses a generic space-access sentence and generic permission failure. Its source lacks the documented space Editor or Owner prerequisite. The frozen SDK also distinguishes absent owner-like role grants; REST073 owns detailed operation contracts.
- Update only the standalone filesystem guide in an isolated branch from si10. State space role prerequisite and bounded permission diagnosis. Keep existing organization and marking controls.
- Verify exact page diff/hash, local navigation and focused topic checks. Record OWASP review, then request independent Tech Lead and QA review. Reader and tenant outcomes remain pending.
