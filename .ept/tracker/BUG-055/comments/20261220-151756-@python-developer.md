Subject: Recovery command design boundary
Created: 2026-12-20T15:17:56
Updated: 2026-12-20T15:17:56
---
## Approved design boundary
Architect comment 20261220-151649 permits a dedicated recovery CLI to move only DEV-STORY-099 Resolved→Deployment, with exact expected status and reason. Q256 is the sole active Blocks/Question exception and remains linked until readback. Other active blockers deny; DEVOPS-056 Canceled is not deployment. CLI must preserve ticket/index/comment state on write failure and pass negative/fault tests before independent TL and QA review. No live recovery attempted.
