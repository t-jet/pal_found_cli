Subject: Literal value exclusion in independent model closure
Created: 2026-11-30T18:49:30
Updated: 2026-11-30T18:49:30
---
## Source closure correction
- Commit e19bd47585da18b532873709d6099d5475d83a29, parent b9beea7, in isolated .ept/tmp/dev065_followup. Modified only tests/test_offline_rest_acceptance.py and tests/test_offline_rest_acceptance_guards.py; created/deleted no tracked files. Both paths verified with git diff --name-status and worktree clean.
- Closure walker now treats Literal arguments as values. A Literal string matching a model class no longer creates a false model dependency. Synthetic negative case failed before correction, passed after. Existing compound forward-union control still proves true dependencies.
## Verification and limits
- Pinned SDK 1.101.0 overlay; 58 focused acceptance/guard tests passed, 1 formal candidate test deselected. Ruff, py_compile, git diff --check passed. No network call, credentials, or new executable dispatch. OWASP check found no new injection or access path.
- DEV-065 stays In Progress. Current candidate changed 46 historical accepted operation pages and still lacks 164 formal QA rows, exact new-hash reader evidence, and QUESTION-205 isolation decision; no full acceptance claim.
