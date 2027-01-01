Subject: Committed debugging guide candidate
Created: 2026-12-20T13:47:26
Updated: 2026-12-20T13:47:26
---
## Implementation
- Candidate 0b35cb819662969627f06e984eeba0690b12b27f descends from d9878b4 in isolated .ept/tmp/work045_dev099; worktree clean.
- Modified only python-transforms.md SHA-256 D6F625E488B7162ECD1BDA4E820CA025BC157ABB40732D6FF3A1B044E9AC9B77 and local-development.md SHA-256 110722EB6FACEF3A1089035F5E6519C986A022B9E4717B4715CBC4EF3B490481. Added tests/test_pipeline_debugging_guides.py under paired UNITTEST-088. No files deleted.
- Preview NameError, build out-of-memory and missing-job evidence have separate decisions. Debugger, traceback, logs and metrics paths follow reviewed official Python debugging source. No tenant run asserted.
## Verification
- Python 3.11.9 pytest focused existing guards plus new test: 30 passed, exit 0. Ruff new test: pass. Git diff --check: pass. Initial default Python lacked httpx; approved D:/app/Python/python.exe rerun passed.
- OWASP review: documentation and read-only tests only; no secrets, network calls, access bypass or unsafe execution added. Build prerequisites and evidence stop remain explicit. Independent CODEREVIEW-091 pending.
