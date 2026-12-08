Subject: J08 and A01 projection correction ready for scoped rereview
Created: 2026-12-04T15:48:10
Updated: 2026-12-04T15:48:10
---
## Files and commit
Successor `0d2e49e5bf4931dc5b59d65cea73692c17839530` has parent `41b4b27fba117ea102b7a4b6eea7706a66127e39` in isolated `.ept/tmp/dev066_projection_successor`; worktree clean. Modified only `tests/fixtures/offline/topic-acceptance/runner.py` (SHA-256 `cdb55bffadb743427e8ab81281ec3a50503c86e9a4df2fb0a8f56fe44ae9398b`) and `tests/test_offline_topic_acceptance.py` (SHA-256 `fa5d4bacbda82492e0bc3e89760cf55333ba96923453e001eacb2fbf8c8efcc7`). Both files exist. No QA prompt or expected file changed.

## Behavior and verification
J08 projects only `name`, `published`, and `payload` from adverse variants; its private `expected` stays outside reader packet. Unknown variant fields and nested private result keys fail closed. A01 accepts exact owning root `pal-found`; all twenty owning skills are enumerated. Stage hashes source before/after copy and compares copied bytes; symlinks, foreign skills, and extra stage entries are rejected. Public `prompts.json` SHA-256 `cfe3939391f4025f5809b17bcc0ab349bc3d1c54348a73c3e480b695f031fcf1` binds test inputs. All 10 J and 20 A public cases project; actual J08/A01 packets stage. No QA oracle read. Exact committed suite: 22 passed in 112.26s. Compileall, Ruff, and `git diff HEAD^ HEAD --check` passed. Existing requests and pytest-asyncio warnings were not suppressed. `time_spent_hours` set to 0.25.

## OWASP review and remaining gate
No credentials, network call, or private QA result file read added. Fixed allowlist, source/copy hash comparison, symlink rejection, and nested result checks cover tested access and integrity risks. Cooperative staging does not isolate reader filesystem or prove prose contains no answer; QA must review public prompts, bind candidate hashes, and run independent reader. Q202, A10/A11 decisions, and full topic acceptance remain open. Request independent architect rereview of this scoped commit. DEV-066 stays In Progress; CODEREVIEW-066 stays New.
