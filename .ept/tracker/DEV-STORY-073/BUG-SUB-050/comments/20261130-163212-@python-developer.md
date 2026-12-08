Subject: Ten Governance operation anchors committed for review
Created: 2026-11-30T16:32:12
Updated: 2026-11-30T16:32:12
---
## BUG-SUB-050 implementation, 2026-11-30
- Isolated skills commit `3d91e1f403f3ab891914253cf2aa3c6936759d9a`, parent `a5a5d4b`. Only `Folder.md`, `Project.md`, and `test_offline_rest_073_semantics.py` changed. Worktree clean; plain `git diff HEAD^..HEAD --check` passes.
- Root cause: Folder procedure links and Project table rows identified methods but created no operation fragments. Added exact headings for all ten listed operations. Kept existing decisions, procedure order, contract links, examples, and access guidance. Folder 104 lines; Project 126 lines.
- Before hashes: Folder `7e5da5472df6bf00b21b14c852bf3c77ef9469b0d8f09aec6cf68d1f7d20355d`; Project `a0d28796c91d543f13e4ff612fd408f62deff63f9ff5a0e17fc1f462a0750928`. Current hashes: Folder `4a631cefbf835d106b3f78f044f3e62b6457811ebf26ec3231f8188ab0be349d`; Project `9ebd8dcc32cf0b403ab24f7ac16abf3502f037f0425c5753e7e674501b25594f`. Historical formal accepted operation count on these pages: zero; pending Governance QA must use new hashes.
- Fail-then-pass: new ten-ID anchor regression failed 10/10 on frozen pages, then passed 10/10 after fix. It checks one heading, unique Markdown slug, exact local contract link and target, and missing/duplicate heading mutations. Final semantics plus catalog: 34 passed. Ruff and diff check pass.
- Broad REST073 run with pinned SDK 1.101.0: 1,920 passed, one `Version.upload` ZIP-byte mismatch outside changed files; exact failed case passed on rerun. This combined run is not reported as wholly green.
- OWASP self-review: static local Markdown and read-only test; no credentials, network calls, executable user input, or access-control change. Regex escapes method names. No new tenant behavior claimed. Request independent Tech Lead review and QA retest at exact commit; TESTEXEC-063 and isolated reader acceptance remain open.
