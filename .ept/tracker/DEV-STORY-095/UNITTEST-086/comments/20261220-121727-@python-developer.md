Subject: Initial synthetic results
Created: 2026-12-20T12:17:27
Updated: 2026-12-20T12:17:27
---
## Results
Candidate 0c0df96994f046d48d85c0ee8845de6a97956692, test file SHA-256 023138747BBF8A0C15B3D87BD36223292B6AD7D758BD2B4D7E5F8C5580913203. python -m pytest tests/test_feature015_advanced_workflows.py -q: 7 PASS, exit 0. Checks Spark column mapping, absent key, 800/801 description boundary and typeclass shape; schemaless empty, oversize, two-file and malformed paths. python -m pytest tests/test_offline_skill_gate.py tests/test_skill_documentation.py tests/test_repository_hygiene.py tests/test_feature015_advanced_workflows.py -q: 25 PASS, exit 0. Tests use synthetic modules/files and no network. Broader documented_examples command had 2 failures initially: own forbidden install prose corrected with focused PASS, and local ModuleNotFoundError: dotenv on unrelated parser import remains environmental. No production Python module coverage percentage applies to two Markdown leaves; scenario assertions listed above.
