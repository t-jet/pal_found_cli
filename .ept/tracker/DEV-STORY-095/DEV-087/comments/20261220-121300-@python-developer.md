Subject: T39 and T41 implementation plan
Created: 2026-12-20T12:13:00
Updated: 2026-12-20T12:13:00
---
## Plan
- Base two self-contained leaves on skills commit 6bb3a884 in isolated .ept/tmp/dev095. Own advanced-python-transforms.md and spark-output-metadata.md only; DEV-086 owns shared navigation.
- Bind DataFusion, cuDF, container, schemaless and Spark metadata claims to reviewed BA/SA/QA design and four official pages. Include explicit prerequisites, result checks and recovery.
- Verify example semantics with synthetic no-network fixtures, focused documentation checks, diff review and independent CODEREVIEW-089. No live tenant, GPU or image-publication credit.

Related docs: BA-DES-015, SA-DES-014, QA FEATURE-015 topic acceptance, DESIGN-086; parent design PR #16.
