Subject: Public reader packet projection candidate
Created: 2026-12-12T21:26:40
Updated: 2026-12-12T21:26:40
---
## Implementation
- Candidate `eb3dbccd117df0de651e66574ab76e47db2eaf19`, parent QA v20 `1a723dcb15b44be7df6568cad428139eb9d8f891`; isolated `.ept/tmp/dev066_reader_projection`. Changed only `tests/fixtures/offline/topic-acceptance/runner.py` and `tests/test_offline_topic_acceptance.py`.
- `write_reader_packet` now seals one selected public task, one owning skill, explicitly named prepared fixtures and an empty fixed answer directory. `task/manifest.json` binds input paths and SHA-256 hashes. `verify_reader_packet` rejects added/changed input bytes, extra directories, links and prefilled output. JSON fixture projection rejects nested private-result keys. QA must freeze the manifest hash externally before reader dispatch.
- QA `prompts.json` SHA-256 `68e2d66fff355866e700ddcc6d926cea917c7aa8439b100aa5d639ef7afb929c` and `expected.json` SHA-256 `814138c17292761f4aa6f6f347fe3c60c9a20b2b182dc7e25cd88f4a4f2513e0` remain unchanged. No reader launched or score assigned; 248 decisions remain PENDING.
## Verification and self-review
- Acceptance suite 25 passed, guard suite 22 passed; after final directory check, 3 focused packet tests passed. Ruff and `git diff --check` passed. Negative checks cover private case fields, nested private fixture JSON, unsafe fixture names, extra files and prefilled answer.
- OWASP Top-10 review: explicit allowlist and path validation limit file exposure; no credentials, network call, or shared state added. Manifest SHA must be recorded by QA to bind subsequent reader attempt. Request independent Tech Lead code and QA public/private packet readback before adoption.
